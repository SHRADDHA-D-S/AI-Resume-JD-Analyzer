
import json
import re
import sys
from typing import TypedDict

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.graph import StateGraph, START, END

from src.config import llm, get_langfuse_handler
from src.prompts import SKILL_EXTRACTION_PROMPT, INTERVIEW_PROMPT


class AgentState(TypedDict, total=False):
    resume_text: str
    jd_text: str
    resume_skills: list
    jd_skills: list
    matched_skills: list
    missing_skills: list
    match_percentage: float
    interview_questions: str
    report: dict


async def run_agent(resume_text: str, jd_text: str):

    client = MultiServerMCPClient({
        "resume_tools": {
            "command": sys.executable,
            "args": ["-m", "src.mcp_server"],
            "transport": "stdio"
        }
    })

    mcp_tools = await client.get_tools()
    tool_map = {tool.name: tool for tool in mcp_tools}

    required_tools = [
        "compute_skill_overlap",
        "save_prep_sheet"
    ]

    for name in required_tools:
        if name not in tool_map:
            raise RuntimeError(f"MCP tool not found: {name}")

    async def extract_skills(state: AgentState):

        prompt = SKILL_EXTRACTION_PROMPT.format(
            resume_text=state["resume_text"][:12000],
            jd_text=state["jd_text"][:8000]
        )

        response = await llm.ainvoke(prompt)
        content = response.content

        match = re.search(r"\{.*\}", content, re.DOTALL)

        if not match:
            raise ValueError(
                "The model did not return valid JSON."
            )

        data = json.loads(match.group())

        return {
            "resume_skills": data["resume_skills"],
            "jd_skills": data["jd_skills"]
        }

    async def score_gap(state: AgentState):

        result = await tool_map["compute_skill_overlap"].ainvoke({
            "resume_skills": state["resume_skills"],
            "jd_skills": state["jd_skills"]
        })

        if isinstance(result, list):
            text_content = next(
                (
                    item["text"]
                    for item in result
                    if isinstance(item, dict)
                    and item.get("type") == "text"
                ),
                None
            )

            if not text_content:
                raise ValueError(
                    f"Unexpected MCP response: {result}"
                )

            result = json.loads(text_content)

        elif isinstance(result, str):
            result = json.loads(result)

        if not isinstance(result, dict):
            raise ValueError(
                f"Expected dictionary, received: {result}"
            )

        return result

    async def generate_questions(state: AgentState):

        if not state["missing_skills"]:

            questions = (
                "No missing skills were identified. "
                "You can prepare by revising the matched skills "
                "and practising role-specific interview questions."
            )

        else:

            prompt = INTERVIEW_PROMPT.format(
                missing_skills=", ".join(
                    state["missing_skills"]
                ),
                jd_text=state["jd_text"][:8000]
            )

            response = await llm.ainvoke(prompt)
            questions = response.content

        report = {
            "resume_skills": state["resume_skills"],
            "jd_skills": state["jd_skills"],
            "matched_skills": state["matched_skills"],
            "missing_skills": state["missing_skills"],
            "match_percentage": state["match_percentage"],
            "interview_questions": questions
        }

        await tool_map["save_prep_sheet"].ainvoke({
            "report": json.dumps(report, indent=4),
            "filename": "preparation_report.json"
        })

        return {
            "interview_questions": questions,
            "report": report
        }

    builder = StateGraph(AgentState)

    builder.add_node("extract_skills", extract_skills)
    builder.add_node("score_gap", score_gap)
    builder.add_node("generate_questions", generate_questions)

    builder.add_edge(START, "extract_skills")
    builder.add_edge("extract_skills", "score_gap")
    builder.add_edge("score_gap", "generate_questions")
    builder.add_edge("generate_questions", END)

    graph = builder.compile()

    handler = get_langfuse_handler()

    config = {
        "recursion_limit": 6,
        "configurable": {
            "thread_id": "resume-jd-session"
        },
        "metadata": {
            "project": "Resume-JD-Skill-Gap-Agent",
            "langfuse_session_id": "resume-jd-session",
            "langfuse_tags": [
                "resume-analysis",
                "skill-gap",
                "interview-preparation"
            ]
        }
    }

    if handler:
        config["callbacks"] = [handler]

    result = await graph.ainvoke(
        {
            "resume_text": resume_text,
            "jd_text": jd_text
        },
        config=config
    )

    return result
