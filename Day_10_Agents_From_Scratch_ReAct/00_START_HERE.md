# Day 10 - Build an AI Agent From Scratch (ReAct)

**What you will learn:** What an agent really is - a loop of Thought -> Action -> Observation - written in plain Python with no framework.

## Before you start
- Finished [Day 00](../Day_00_Setup_uv_and_Python/00_START_HERE.md) once (your uv project, `.env` and notebook kernel are ready).
- Open a terminal **inside this folder**:
  ```bash
  cd Day_10_Agents_From_Scratch_ReAct
  ```
- Keys: `EURI_API_KEY` + `EURI_URL` (LLM `euri-auto`). `GITHUB_TOKEN` optional.

## 📦 Step 1 - Install today's packages
Run this in the terminal (from this Day folder or the course root — uv finds your project automatically):
```bash
uv add google-genai rich requests
```
| Package | What it is for |
|---|---|
| `google-genai` | Google's official Gemini SDK (no LangChain) |
| `rich` | colourful, pretty terminal output |
| `requests` | make HTTP calls to web APIs |

> 🔎 Afterwards open `pyproject.toml` (course root) and find the new lines. We always install the **latest** versions, so your version numbers may be newer than your classmates' — that's normal.

<details>
<summary>🧯 Something went wrong? Click here</summary>

| You see... | What to do |
|---|---|
| `ModuleNotFoundError: No module named 'google.genai'` | the package is not installed — run today's `uv add` command above |
| `No solution found when resolving dependencies` | two packages need versions that don't fit together. Read the error from the bottom, then try `uv add "<package>"` without a version, or limit it: `uv add "<package><X"` (see Day 00). |
| Notebook: `No module named ...` but `uv run` works | select the `.venv (Python 3.12)` kernel from the course folder |
</details>

## Lessons (do them in this order)
| # | Lesson | How to run |
|---|--------|------------|
| 0 | 🐍 **Python basics for today** — the Python used in this day, explained very simply (no API key needed) | open 00_python_basics.ipynb |
| 1 | Read README.md (how the loop works) | - |
| 2 | Look at the tools | open tools.py |
| 3 | Run the agent | `uv run python main.py` |

> `.ipynb` files are Jupyter notebooks. Open them in VS Code (choose the `.venv` kernel from the course root) or `uv add jupyterlab` once and run `uv run jupyter lab`.

---
[<- Day_09_RAG_Advanced_Retrieval](../Day_09_RAG_Advanced_Retrieval/00_START_HERE.md) | [Day_11_LangGraph_Basics_Workflows ->](../Day_11_LangGraph_Basics_Workflows/00_START_HERE.md)
