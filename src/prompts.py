
SKILL_EXTRACTION_PROMPT = """
/no_think
You are an expert resume and job description analyzer.

Extract technical and professional skills from the given text.

Return ONLY valid JSON in this format:
{{
  "resume_skills": ["Python", "SQL"],
  "jd_skills": ["Python", "SQL", "AWS"]
}}

Rules:
- Extract only skills explicitly mentioned.
- Remove duplicate skills.
- Use standard skill names.
- Do not invent skills.
- Return JSON only.

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}
"""

INTERVIEW_PROMPT = """
/no_think
You are an experienced technical interviewer.

Generate 5 interview questions based on the candidate's missing skills.

Missing skills:
{missing_skills}

Job description:
{jd_text}

Return a numbered list of five clear and relevant interview questions.
"""
