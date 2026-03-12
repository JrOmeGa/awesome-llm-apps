# CLAUDE.md — AI Assistant Guide for awesome-llm-apps

## Repository Overview

**awesome-llm-apps** is a curated collection of 100+ educational LLM application examples and AI agent implementations. The repository is primarily a learning resource showcasing practical uses of LLMs across multiple frameworks, providers, and use cases. It is maintained by Shubham Saboo and licensed under Apache 2.0.

---

## Directory Structure

```
awesome-llm-apps/
├── starter_ai_agents/           # 16 beginner-friendly agent projects
├── advanced_ai_agents/          # 37+ production-oriented agent projects
│   ├── single_agent_apps/       # Single-agent implementations
│   ├── multi_agent_apps/        # Multi-agent coordination
│   └── agent_teams/             # Complex team-based agents
├── ai_agent_framework_crash_course/  # 23 framework tutorials
│   ├── google_adk_crash_course/ # Google Agent Development Kit tutorials
│   └── openai_agents_sdk_crash_course/ # OpenAI Agents SDK tutorials
├── awesome_agent_skills/        # 21 reusable skill modules
├── docs/                        # Documentation assets and banners
├── mcp_ai_agents/               # 6 Model Context Protocol agent projects
├── rag_tutorials/               # 22+ Retrieval-Augmented Generation examples
├── advanced_llm_apps/           # 34+ specialized LLM applications
│   ├── chat_with_X/             # Document/content interaction apps
│   ├── llm_apps_with_memory/    # Memory-enabled LLM apps
│   ├── llm_fine_tuning/         # Model fine-tuning tutorials
│   └── llm_optimization_tools/  # Token and context optimization
├── voice_ai_agents/             # 3 voice-enabled agent projects
├── .github/workflows/claude.yml # GitHub Actions CI: Claude PR assistant
├── README.md
└── LICENSE                      # Apache 2.0
```

---

## Technology Stack

### Primary Language
- **Python** — Used in ~90% of all projects. Minimum version: Python 3.8+.

### LLM Providers
| Provider | Models | Common Use |
|---|---|---|
| OpenAI | GPT-4o, GPT-4, o1 | Most widely used across examples |
| Anthropic | Claude models | Multi-agent, reasoning tasks |
| Google | Gemini models | RAG, ADK crash course |
| xAI | Grok models | Finance, specialized agents |
| Meta / OSS | Llama 3.1, 3.2 | Local LLM alternatives |
| Alibaba | Qwen | Local LLM alternatives |
| DeepSeek | DeepSeek-R1 | Reasoning agents |

### Agent Frameworks
- **Agno** (`>=2.2.10`) — Dominant framework in starter and advanced agents
- **OpenAI Agents SDK** — Used in crash course and newer agents
- **Google ADK** — Google Agent Development Kit crash course
- **LangChain** — Orchestration and RAG pipelines
- **CrewAI** — Multi-agent orchestration
- **LiteLLM** — LLM provider abstraction layer

### UI
- **Streamlit** — Used in ~80% of all projects for rapid web UI
- **Electron** — One desktop app (`thinkpath_chatbot_app`)
- **React/Next.js** — A few frontend-heavy projects

### Databases & Vector Stores
- ChromaDB, Pinecone, Weaviate — Vector stores for RAG
- SQLite / PostgreSQL — Persistent storage
- In-memory stores — Simple agent memory

### Local LLM Runners
- **Ollama** — Primary local model runner
- **LM Studio** — Alternative local model manager
- **HuggingFace Transformers** — Direct inference

### Common Libraries
- `python-dotenv` — Environment variable management
- `pydantic` — Data validation and structured outputs
- `PyPDF2` — PDF processing
- `firecrawl` — Web scraping
- `streamlit` — UI

---

## Project Patterns & Conventions

### Naming Conventions
| Pattern | Meaning |
|---|---|
| `ai_*_agent` | Agent-based project |
| `*_rag` / `rag_*` | RAG (Retrieval-Augmented Generation) project |
| `chat_with_*` | Chat/Q&A over a data source |
| `*_crash_course` / `*_tutorials` | Educational, step-by-step tutorials |
| `local_*` | Local LLM variant of a project |

### File/Directory Naming
- **Directories:** `snake_case`
- **Python files:** `snake_case` (e.g., `agent.py`, `local_agent.py`)
- **Markdown files:** uppercase (`README.md`, `CLAUDE.md`, `SKILL.md`, `AGENTS.md`)

### Standard Project Structure

**Starter Agent (minimal):**
```
project_name/
├── README.md          # Setup, usage, API key instructions
├── agent.py           # Main agent logic
├── local_agent.py     # Optional: local LLM variant
└── requirements.txt   # Python dependencies
```

**Advanced Agent (modular):**
```
project_name/
├── README.md
├── agent_main.py      # Entry point
├── tools/             # Custom tool definitions
├── config/            # Settings, constants
├── utils/             # Helper functions
├── requirements.txt
└── .env.example       # Template for required env vars
```

**Framework Crash Course (tutorial):**
```
N_tutorial_name/       # Numbered for progression
├── README.md
├── main.py            # Runnable example
└── requirements.txt
```

**Skill Module:**
```
skill_name/
├── SKILL.md           # Skill metadata and introduction
├── AGENTS.md          # Compiled rules and patterns
└── rules/             # Detailed rule files by category
    ├── category-priority-name.md
    └── ...
```

---

## Development Conventions

### Environment Variables
- All API keys and secrets are stored in `.env` files (never committed)
- Projects always provide a `.env.example` or list required variables in the README
- Load with `python-dotenv`: `from dotenv import load_dotenv; load_dotenv()`

### Cloud vs. Local Variants
Many projects offer both options:
- `agent.py` — Cloud LLM version (OpenAI, Anthropic, etc.)
- `local_agent.py` — Local LLM version (Ollama, LM Studio)

### Dependency Management
- Each project has its own `requirements.txt`
- No monorepo-level dependency file exists; install per-project
- Install: `pip install -r requirements.txt`

### Running Projects
Most projects run via Streamlit:
```bash
streamlit run agent.py
```
Some use plain Python:
```bash
python agent.py
```

### Code Style
- Prefer readability and clarity over brevity (this is a learning resource)
- Inline comments are used to explain key concepts
- Functions are kept small and focused
- Separate tools, config, and utilities into their own files in complex projects

---

## Adding New Projects

When adding a new project:

1. **Choose the correct top-level directory** based on project type:
   - Beginner, single-focus → `starter_ai_agents/`
   - Complex, production-oriented → `advanced_ai_agents/`
   - RAG-focused → `rag_tutorials/`
   - Framework tutorial → `ai_agent_framework_crash_course/`
   - Voice interaction → `voice_ai_agents/`
   - MCP integration → `mcp_ai_agents/`
   - Advanced/specialized app → `advanced_llm_apps/`

2. **Follow the appropriate project structure** (see above).

3. **Always include:**
   - `README.md` with: description, features, setup instructions, required API keys, usage examples
   - `requirements.txt` with pinned or minimum versions
   - `.env.example` listing all required environment variables (no values)

4. **Follow naming conventions:** `snake_case` for directories and Python files.

5. **Provide a local LLM variant** where practical.

6. **Do not add** a root-level `requirements.txt` or modify global config; each project is self-contained.

---

## CI/CD

**GitHub Actions** (`.github/workflows/claude.yml`):
- Triggers on: issue comments, PR review comments, PR reviews, issues — all containing `@claude`
- Runs: `anthropics/claude-code-action@beta`
- Required secret: `ANTHROPIC_API_KEY`
- Timeout: 60 minutes
- Permissions: read on contents/PRs/issues, write on id-tokens

To interact with the bot on a PR or issue, comment `@claude <your request>`.

---

## Skill Modules (`awesome_agent_skills/`)

Reusable, composable agent skill definitions. Each skill contains:
- **`SKILL.md`** — Metadata, description, and introduction to the skill
- **`AGENTS.md`** — Compiled behavioral rules the agent should follow
- **`rules/`** — Modular rule files organized by category and priority

Available skills include: `code-reviewer`, `data-analyst`, `debugger`, `deep-research`, `fullstack-developer`, `python-expert`, `technical-writer`, `content-creator`, `academic-researcher`, `strategy-advisor`, `visualization-expert`, `project-planner`, `sprint-planner`, `meeting-notes`, `email-drafter`, `ux-designer`, `fact-checker`, `decision-helper`, `editor`, and more.

---

## Common Pitfalls & Notes for AI Assistants

- **No global install:** Never assume a shared virtual environment. Each project manages its own dependencies.
- **API key handling:** Never hardcode API keys. Always use `os.environ` or `python-dotenv`.
- **Streamlit is the default UI:** When adding interactivity, default to Streamlit unless the project already uses something else.
- **Local LLM support:** When implementing agents, consider providing an `Ollama`-based local variant.
- **Framework choice:** New agent projects should default to **Agno** (most consistent with existing codebase) unless the project is specifically a framework tutorial.
- **Minimal abstraction:** This is a learning resource. Prefer clear, explicit code over clever abstractions. Avoid premature generalization.
- **Each project is standalone:** Do not create cross-project imports or shared utilities at the repo level.
- **READMEs are required:** Every new directory must have a `README.md`.
- **Do not modify `.github/workflows/claude.yml`** without understanding the Claude PR bot integration.
