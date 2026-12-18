
import asyncio
import json
import streamlit as st
from pypdf import PdfReader

from src.graph import run_agent


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("AI Resume vs Job Description Analyzer")
st.caption(
    "AI-powered skill gap analysis and interview preparation"
)

st.markdown("---")

resume_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

jd_text = st.text_area(
    "Paste the Job Description",
    height=250,
    placeholder="Paste the complete job description here..."
)

if st.button("Analyze My Resume", type="primary"):

    if not resume_file:
        st.error("Please upload your resume.")

    elif not jd_text.strip():
        st.error("Please enter a job description.")

    else:
        try:
            reader = PdfReader(resume_file)

            resume_text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

            if not resume_text.strip():
                st.error(
                    "Could not extract text from this PDF."
                )

            else:
                with st.spinner(
                    "AI Agent is analyzing your resume..."
                ):
                    result = asyncio.run(
                        run_agent(resume_text, jd_text)
                    )

                st.success("Analysis completed!")

                st.subheader("Skill Match Results")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Skill Match",
                    f"{result['match_percentage']}%"
                )

                col2.metric(
                    "Matched Skills",
                    len(result["matched_skills"])
                )

                col3.metric(
                    "Missing Skills",
                    len(result["missing_skills"])
                )

                st.subheader("Matched Skills")
                st.write(result["matched_skills"])

                st.subheader("Missing Skills")
                st.write(result["missing_skills"])

                st.subheader("Interview Preparation")
                st.markdown(result["interview_questions"])

                st.download_button(
                    "Download Preparation Report",
                    data=json.dumps(
                        result["report"],
                        indent=4
                    ),
                    file_name="preparation_report.json",
                    mime="application/json"
                )

        except Exception as error:
            st.error(f"Analysis failed: {error}")
