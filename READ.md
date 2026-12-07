# Two-Agent Crew for a Tech Newsletter (CrewAI)

A sequential multi-agent AI system built with **CrewAI** and **SerperDevTool** that researches the top 3 daily technology news stories and condenses them into a crisp, 5-line daily tech newsletter.

---

## 📋 Project Overview

In this project, two specialized AI agents collaborate in a sequential pipeline (`Process.sequential`):

1. **Senior Tech News Researcher (`researcher`):**
   - Equipped with `SerperDevTool` to search the live web.
   - Finds the top 3 most significant technology news stories of the day, gathering headlines, facts, and context.
2. **Tech Newsletter Editor (`writer`):**
   - **No tools assigned** (cannot search the web).
   - Receives the Researcher's output via task `context` and distills the findings into a strictly formatted **5-line newsletter**.

> **Why restrict the Writer's tools?**  
> If the Writer has access to a search tool, it may ignore the Researcher's work and perform redundant searches instead of focusing purely on editing and formatting.

---

## 🏗️ Architecture & Workflow

```text
[Start: crew.kickoff()]
         │
         ▼
┌──────────────────────────────────────────┐
│  Task 1: find_task                       │
│  Agent: Senior Tech News Researcher      │
│  Tool: SerperDevTool (Live Web Search)   │
│  Output: Top 3 structured tech stories   │
└──────────────────────────────────────────┘
         │
         │  Passed explicitly via context=[find_task]
         ▼
┌──────────────────────────────────────────┐
│  Task 2: write_task                      │
│  Agent: Tech Newsletter Editor           │
│  Tools: None                             │
│  Output: Strictly 5-line newsletter      │
└──────────────────────────────────────────┘
         │
         ▼
[Final Output Printed to Terminal]
```

---

## 🛠️ Prerequisites & Setup

### 1. Python Version Requirement
- **Recommended:** Python **3.11** or **3.12**
- *Note:* Newer versions like Python 3.14 may lack prebuilt wheels for dependencies such as `regex` and `tiktoken`, causing C++/Rust compilation errors during installation.

### 2. Create and Activate a Virtual Environment

#### Windows (`cmd` / Command Prompt)
```cmd
py -3.12 -m venv venv
.\venv\Scripts\activate.bat
```

#### Windows (`PowerShell`)
```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

#### macOS / Linux (`bash` / `zsh`)
```bash
python3.12 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Upgrade `pip` and install `crewai` along with its tools package (note the double quotes on Windows):
```bash
python -m pip install --upgrade pip
pip install "crewai[tools]"
```

### 4. Configure API Keys
You need two API keys:
1. **OpenAI API Key** (`OPENAI_API_KEY`) — Powers the LLM reasoning for both agents.
2. **Serper API Key** (`SERPER_API_KEY`) — Powers Google Search via `SerperDevTool` (get a free key at [serper.dev](https://serper.dev)).

#### Option A: Set via Terminal Environment Variables
- **Windows (`cmd`):**
  ```cmd
  set OPENAI_API_KEY=your-openai-key
  set SERPER_API_KEY=your-serper-key
  ```
- **Windows (`PowerShell`):**
  ```powershell
  $env:OPENAI_API_KEY="your-openai-key"
  $env:SERPER_API_KEY="your-serper-key"
  ```
- **macOS / Linux:**
  ```bash
  export OPENAI_API_KEY="your-openai-key"
  export SERPER_API_KEY="your-serper-key"
  ```

#### Option B: Use a `.env` File
Create a `.env` file in the root project folder (do **not** commit this file to GitHub):
```env
OPENAI_API_KEY=your-openai-key
SERPER_API_KEY=your-serper-key
```

---

## 📂 Project Structure

```text
Two-Agent Crew for a Tech Newsletter/
├── venv/               # Python 3.12 virtual environment
├── news_crew.py        # Main CrewAI application (agents, tasks, sequential crew)
├── .env                # Optional environment variables file (ignored by Git)
└── read.md             # Project documentation
```

---

## 🔍 How `news_crew.py` Works

1. **Environment & Tool Initialization:**
   - Loads environment variables via `dotenv` and verifies both `OPENAI_API_KEY` and `SERPER_API_KEY` exist.
   - Initializes `search_tool = SerperDevTool()` and injects `datetime.now()` so the Researcher targets today's news.
2. **Agent Definitions:**
   - `researcher`: Configured with `role`, `goal`, `backstory`, `tools=[search_tool]`, and `verbose=True`.
   - `writer`: Configured with `role`, `goal`, `backstory`, `verbose=True`, and **no tools**.
3. **Sequential Task Handoff (`context`):**
   - `find_task` gathers 3 detailed tech news stories.
   - `write_task` includes `context=[find_task]`, which explicitly passes the Researcher's output into the Writer's prompt.
   - `write_task`'s `expected_output` enforces a strict 5-line template.
4. **Execution:**
   - `Crew(..., process=Process.sequential, verbose=True)` runs `find_task` first and `write_task` second, printing step-by-step agent reasoning and the final newsletter.

---

## ▶️ Running the Project

Ensure your `(venv)` is activated and your API keys are set, then run:

```bash
python news_crew.py
```

### Expected Output Format
```text
Tech in 5 lines
1. <First tech news story summarized in one crisp line>
2. <Second tech news story summarized in one crisp line>
3. <Third tech news story summarized in one crisp line>
Why it matters: <One-line takeaway explaining the broader impact of today's news>
```

---

## 🐛 Troubleshooting Common Issues

| Issue | Cause | Solution |
| :--- | :--- | :--- |
| `ERROR: Invalid requirement: "'crewai[tools]'"` | Windows terminals treat single quotes literally instead of grouping strings. | Use double quotes: `pip install "crewai[tools]"` |
| `Failed building wheel for regex / tiktoken` | Python 3.14 lacks prebuilt binary wheels for these packages. | Recreate `venv` with Python 3.12 (`py -3.12 -m venv venv`). |
| `'Remove-Item' is not recognized` | Running PowerShell commands inside Windows Command Prompt (`cmd`). | Use `rmdir /s /q venv` in `cmd`, or switch terminal profile to PowerShell. |
| Writer outputs generic/outdated news | `context=[find_task]` was omitted from `write_task`. | Ensure `context=[find_task]` is set on `write_task` so it receives the Researcher's results. |

---

## ✅ Assignment Verification & Submission Checklist

- [ ] **Single-file implementation:** All agent, task, and crew code lives inside `news_crew.py`.
- [ ] **Multi-day verification:** Run `python news_crew.py` on two different days to confirm live search updates the stories.
- [ ] **GitHub Push:** Push `news_crew.py` (and `read.md`) to GitHub and share the repository link on WhatsApp.
- [ ] **Screenshot:** Capture a full terminal run showing `SerperDevTool` search logs and the 5-line newsletter.
- [ ] **Video Recording:** Record the crew running end-to-end and share it in the community.