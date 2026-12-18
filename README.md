
# AI Resume vs Job Description Analyzer

An AI-powered agent that analyzes a candidate's resume against a job description, identifies matching and missing skills, calculates a skill match percentage, and generates targeted interview preparation questions.

## 1. Problem Statement

Job seekers often find it difficult to identify whether their skills match a particular job description.

Manually comparing resumes with job requirements takes time and makes it difficult to identify skill gaps.

This project automates the process using a local LLM, LangGraph, and MCP tools.

## 2. Project Objectives

- Extract skills from resumes and job descriptions.
- Identify matching and missing skills.
- Calculate a deterministic skill match percentage.
- Generate interview questions based on missing skills.
- Save the analysis as a downloadable JSON report.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | User interface |
| Ollama | Local LLM execution |
| Qwen2.5:1.5B | Local language model |
| LangChain | LLM integration |
| LangGraph | Agent workflow orchestration |
| FastMCP | Custom MCP tool server |
| langchain-mcp-adapters | MCP client integration |
| Langfuse | Tracing and observability |
| PyPDF | Resume PDF extraction |
| Pydantic | Data validation support |

## 4. System Architecture

The project follows a sequential Plan-and-Execute workflow using LangGraph.

### Workflow

1. Extract Skills
   - Reads resume text and job description.
   - Uses the local Ollama model to extract skills.

2. Score Skill Gap
   - Uses the MCP tool `compute_skill_overlap`.
   - Identifies matched and missing skills.
   - Calculates the skill match percentage.

3. Generate Interview Questions
   - Generates targeted interview questions based on missing skills.
   - Uses the MCP tool `save_prep_sheet` to save the report.

### Architecture Flow

User Input → Streamlit Interface → Resume PDF Extraction → LangGraph Agent

LangGraph:
- Extract Skills
- Score Skill Gap
- Generate Interview Questions

Output:
- Skill Match Percentage
- Matched Skills
- Missing Skills
- Interview Questions
- JSON Preparation Report

## 5. MCP Tools

Two custom MCP tools are implemented using FastMCP.

### compute_skill_overlap

- Accepts resume skills and job description skills.
- Calculates matching skills.
- Identifies missing skills.
- Returns the skill match percentage.

### save_prep_sheet

- Accepts the preparation report.
- Saves the report in JSON format.
- Stores the output in the data directory.

## 6. Langfuse Observability

Langfuse is integrated to monitor the agent workflow.

The recorded trace includes:

- extract_skills
- score_gap
- generate_questions
- ChatOllama calls
- compute_skill_overlap
- save_prep_sheet

The traces provide execution timing, token usage, and workflow visibility.

## 7. Evaluation

The deterministic skill overlap function was tested using 10 test cases.

| Evaluation Metric | Result |
|---|---:|
| Total test cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Evaluation accuracy | 100% |

The test cases cover:
- Complete skill matching.
- No matching skills.
- Partial skill matching.
- Empty job description.
- Empty resume skills.
- Duplicate skills.
- Uppercase and lowercase differences.
- Leading and trailing spaces.

Run the evaluation:

```powershell
python .\eval\run_eval.py
```

Results are saved in:

`eval/evaluation_results.json`

Note: The 100% result measures deterministic skill-overlap calculations against the expected test cases. It does not measure LLM extraction accuracy.

## 8. Failure Case Analysis

A limitation was identified in exact skill-name matching.

For example:
- Scikit-learn
- sklearn

These names can refer to the same library but may be treated as different skills.

The current implementation handles case differences, whitespace, and duplicates. Synonym handling and alternative skill requirements are future improvements.

Detailed documentation is available in:

`eval/failure_case.md`

## 9. Project Structure

```text
Resume_JD_Agent/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── prompts.py
│   ├── mcp_server.py
│   ├── graph.py
│   └── app.py
│
├── data/
│   └── preparation_report.json
│
├── eval/
│   ├── dataset.json
│   ├── run_eval.py
│   ├── evaluation_results.json
│   └── failure_case.md
│
├── docs/
│   └── langfuse_traces/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 10. Installation and Execution

### Prerequisites

- Python 3.12
- Ollama
- Git

### Step 1: Clone the repository

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
cd Resume_JD_Agent
```

### Step 2: Create virtual environment

```powershell
python -m venv .venv
```

### Step 3: Activate virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 5: Download Ollama model

```powershell
ollama pull qwen2.5:1.5b
```

### Step 6: Configure environment variables

Create a `.env` file using `.env.example`.

Configure:
- OLLAMA_MODEL
- OLLAMA_BASE_URL
- LANGFUSE_PUBLIC_KEY
- LANGFUSE_SECRET_KEY
- LANGFUSE_BASE_URL

### Step 7: Run the application

```powershell
$env:PYTHONPATH = (Get-Location).Path
streamlit run src/app.py
```

### Step 8: Run evaluation

```powershell
python eval/run_eval.py
```

## 11. Sample Output

The application displays:

- Resume skills.
- Job description skills.
- Skill match percentage.
- Matched skills.
- Missing skills.
- Targeted interview questions.

The user can also download the preparation report as a JSON file.

## 12. Project Evidence

Langfuse tracing screenshots:

`docs/langfuse_traces/`

Evaluation results:

`eval/evaluation_results.json`

## 13. Future Enhancements

- Improve skill synonym recognition.
- Support DOCX resumes.
- Improve alternative skill requirement detection.
- Add more evaluation cases.
- Improve interview question personalization.
- Add resume improvement suggestions.

## 14. Conclusion

The AI Resume vs Job Description Analyzer demonstrates how local LLMs, LangGraph, and MCP tools can work together to automate resume analysis and interview preparation.

The project combines AI-based skill extraction, deterministic skill matching, agent orchestration, and observability into one application.
