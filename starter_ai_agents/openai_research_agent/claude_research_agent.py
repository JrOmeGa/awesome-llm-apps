import os
import streamlit as st
from datetime import datetime
from dotenv import load_dotenv
from pydantic import BaseModel

from agno.agent import Agent
from agno.models.anthropic import Claude
from agno.team import Team
from agno.tools.duckduckgo import DuckDuckGoTools

# Load environment variables
load_dotenv()

# Set up page configuration
st.set_page_config(
    page_title="Claude Research Agent",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# App title and description
st.title("📰 Claude Research Agent")
st.subheader("Powered by Claude + Agno Framework")
st.markdown(
    """
This app demonstrates a multi-agent research system using Anthropic's Claude model
and the Agno framework. Three agents coordinate to research topics and generate
comprehensive reports.
"""
)

# Create sidebar for input and controls
with st.sidebar:
    st.header("Configuration")
    anthropic_key = st.text_input("Anthropic API Key:", type="password")
    if anthropic_key:
        st.session_state.anthropic_key = anthropic_key
        st.success("API key saved!")
    elif os.environ.get("ANTHROPIC_API_KEY"):
        st.session_state.anthropic_key = os.environ["ANTHROPIC_API_KEY"]
        st.success("Using API key from environment.")
    else:
        st.warning("Please enter your Anthropic API key to proceed.")

    st.divider()
    st.header("Research Topic")
    user_topic = st.text_input("Enter a topic to research:")
    start_button = st.button("Start Research", type="primary", disabled=not user_topic)

    st.divider()
    st.subheader("Example Topics")
    example_topics = [
        "What are the best cruise lines in USA for first-time travelers?",
        "What are the best affordable espresso machines for someone upgrading from a French press?",
        "What are the best off-the-beaten-path destinations in India for a solo traveler?",
    ]
    for topic in example_topics:
        if st.button(topic):
            user_topic = topic
            start_button = True


# Define data models for structured output
class ResearchPlan(BaseModel):
    topic: str
    search_queries: list[str]
    focus_areas: list[str]


class ResearchReport(BaseModel):
    title: str
    outline: list[str]
    report: str
    sources: list[str]
    word_count: int


# Initialize session state
if "collected_facts" not in st.session_state:
    st.session_state.collected_facts = []
if "research_done" not in st.session_state:
    st.session_state.research_done = False
if "report_result" not in st.session_state:
    st.session_state.report_result = None

# Main content area with two tabs
tab1, tab2 = st.tabs(["Research Process", "Report"])

if start_button and "anthropic_key" in st.session_state:
    # Reset state
    st.session_state.collected_facts = []
    st.session_state.research_done = False
    st.session_state.report_result = None

    api_key = st.session_state.anthropic_key
    claude_model = Claude(id="claude-sonnet-4-20250514", api_key=api_key)

    # Define the 3 agents
    triage_agent = Agent(
        name="Triage Agent",
        role="Research coordinator who creates research plans",
        model=claude_model,
        tools=[DuckDuckGoTools()],
        instructions=[
            "You are the coordinator of a research operation.",
            "Given a research topic, create a structured research plan.",
            "Identify 3-5 specific search queries that will help gather information.",
            "Identify 3-5 key focus areas to investigate.",
            "Return your plan clearly with: topic, search queries, and focus areas.",
        ],
        markdown=True,
    )

    research_agent = Agent(
        name="Research Agent",
        role="Web researcher who gathers information on topics",
        model=claude_model,
        tools=[DuckDuckGoTools()],
        instructions=[
            "You are a research assistant who searches the web for information.",
            "Given a research topic, search for relevant information using web search.",
            "Produce concise summaries of 2-3 paragraphs (under 300 words).",
            "Capture the main points and essential facts.",
            "Write succinctly — this will be consumed by someone synthesizing a report.",
        ],
        markdown=True,
    )

    editor_agent = Agent(
        name="Editor Agent",
        role="Senior researcher who writes comprehensive research reports",
        model=claude_model,
        instructions=[
            "You are a senior researcher tasked with writing a cohesive research report.",
            "You will be provided with a research topic and initial research from assistants.",
            "First, create an outline describing the report structure and flow.",
            "Then, generate a comprehensive report in markdown format.",
            "Aim for 5-10 pages of content, at least 1000 words.",
            "Include sources where possible.",
        ],
        markdown=True,
    )

    # Create the research team
    research_team = Team(
        name="Research Team",
        model=claude_model,
        members=[triage_agent, research_agent, editor_agent],
        instructions=[
            "You coordinate a research team to produce comprehensive research reports.",
            "First, ask the Triage Agent to create a research plan for the topic.",
            "Then, ask the Research Agent to search the web and gather information based on the plan.",
            "Finally, ask the Editor Agent to synthesize all findings into a detailed report.",
            "The final output should be a well-structured markdown report.",
        ],
        markdown=True,
        show_members_responses=True,
    )

    with tab1:
        with st.spinner(f"Researching: {user_topic}"):
            st.write("🔍 **Starting research team...**")
            st.write(f"📋 **Topic**: {user_topic}")

            try:
                response = research_team.run(
                    f"Research this topic thoroughly and produce a comprehensive report: {user_topic}",
                    stream=False,
                )

                report_content = response.content
                st.session_state.report_result = report_content
                st.session_state.research_done = True

                st.write("✅ **Research Complete! Report Generated.**")
                st.write("*See the Report tab for the full document.*")

            except Exception as e:
                st.error(f"An error occurred during research: {str(e)}")
                st.session_state.report_result = (
                    f"# Research on {user_topic}\n\n"
                    f"An error occurred during the research process. "
                    f"Please try again or use a different topic.\n\n"
                    f"Error: {str(e)}"
                )
                st.session_state.research_done = True

# Display results in the Report tab
with tab2:
    if st.session_state.research_done and st.session_state.report_result:
        report_content = st.session_state.report_result

        st.markdown(report_content)

        # Download button
        st.download_button(
            label="Download Report",
            data=report_content,
            file_name=f"research_report_{user_topic[:30].replace(' ', '_')}.md",
            mime="text/markdown",
        )
    else:
        st.info("Enter a topic and click 'Start Research' to generate a report.")
