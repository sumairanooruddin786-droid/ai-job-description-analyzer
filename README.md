# 🔍 HireLens: AI Job Description Analyzer

An AI assistant that turns a job description into a structured hiring report using a 4-node **LangGraph** workflow.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-4_Nodes-green)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![React](https://img.shields.io/badge/React-UI-61DAFB)
![Groq](https://img.shields.io/badge/LLM-Groq-orange)

! [home](docs/screenshots/home.png)


## ✨ Features

- Extracts job title, company, experience and required skills
- Classifies job category and employment type
- Separates technical and soft skills and ranks the top 3
- Shows skills as tags and highlights them in the original text
- Shows the live progress of each node
- Exports the report as a JSON file
- Handles empty, too short, too long and non-job input

## 🔄 Workflow

```mermaid
flowchart LR
    A[Job Description] --> B[1. Information Extraction]
    B -- Valid job post --> C[2. Job Classification]
    B -- Not a job post --> X[Error Message]
    C --> D[3. Skill Analysis]
    D --> E[4. Hiring Report]
```

| Node | Function | Output |
|---|---|---|
| Information Extraction | `extract` | Title, company, experience, skills |
| Job Classification | `classify` | Category, employment type |
| Skill Analysis | `analyze_skills` | Technical, soft and top 3 skills |
| Hiring Report | `build_report` | Validated structured report |

Each node reads from and writes to a shared LangGraph state. Pydantic models validate the data.

## 🛠️ Tech Stack

- **Workflow:** LangGraph
- **LLM:** Groq (`openai/gpt-oss-120b`)
- **Validation:** Pydantic
- **Backend:** FastAPI
- **Frontend:** React (loaded from CDN, no build step)

## 📁 Project Structure

```
ai-job-description-analyzer/
├── app/
│   ├── schemas.py         # Pydantic models
│   ├── nodes.py           # The 4 LangGraph nodes
│   ├── graph.py           # Workflow definition
│   └── main.py            # FastAPI streaming API
├── frontend/
│   └── index.html         # React UI
├── docs/                  # Project report and presentation
├── .env.example
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

```bash
git clone https://github.com/YOUR_USERNAME/ai-job-description-analyzer.git
cd ai-job-description-analyzer
python -m venv venv
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env         # Mac/Linux: cp .env.example .env
```

Add your key from [console.groq.com](https://console.groq.com) to `.env`:

```
GROQ_API_KEY=your_key_here
GROQ_MODEL=openai/gpt-oss-120b
```

Run the app:

```bash
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 (an internet connection is required).

## 📋 Example

**Input**

> ABC Technologies is hiring a full-time AI Engineer with 2-4 years of experience. Required skills: Python, FastAPI, LangGraph and SQL. Strong communication and teamwork needed.

**Output (sample)**

| Field | Value |
|---|---|
| Job Title | AI Engineer |
| Company | ABC Technologies |
| Experience | 2-4 years |
| Category | AI |
| Employment Type | Full-time |
| Technical Skills | Python, FastAPI, LangGraph, SQL |
| Soft Skills | Communication, Teamwork |
| Top 3 Skills | Python, LangGraph, FastAPI |

## 🔮 Future Improvements

- Upload job descriptions as PDF
- Match resumes against the job
- Save report history

## 👩‍💻 Author

**Sumaira**