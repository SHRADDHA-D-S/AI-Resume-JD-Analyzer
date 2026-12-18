
from fastmcp import FastMCP
import json
from pathlib import Path

mcp = FastMCP("Resume-JD-Preparation-Agent")

@mcp.tool()
def compute_skill_overlap(resume_skills: list[str], jd_skills: list[str]) -> dict:
    """Calculate matched skills, missing skills and skill match percentage."""

    normalize = lambda skills: {s.strip().lower() for s in skills if s.strip()}

    resume = normalize(resume_skills)
    required = normalize(jd_skills)

    matched = sorted(resume.intersection(required))
    missing = sorted(required - resume)

    percentage = round(
        len(matched) / len(required) * 100, 2
    ) if required else 0

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "match_percentage": percentage
    }

@mcp.tool()
def save_prep_sheet(report: str, filename: str = "preparation_report.json") -> str:
    """Save the candidate's interview preparation report."""

    output_dir = Path("data")
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / filename
    output_path.write_text(report, encoding="utf-8")

    return f"Report saved successfully: {output_path}"

if __name__ == "__main__":
    mcp.run()
