import re
from pypdf import PdfReader
import streamlit as st

st.set_page_config(page_title="Resume Skill & Career Recommender", page_icon="🎯")

ROLES = {
    "Data & AI": {
        "skills": ["python", "sql", "machine learning", "pandas", "numpy", "statistics", "power bi", "tableau"],
        "advice": "Practice SQL + Python data projects and learn basic machine learning."
    },
    "Web Development": {
        "skills": ["html", "css", "javascript", "react", "node.js", "git", "sql"],
        "advice": "Build 2–3 complete websites and push your code to GitHub."
    },
    "Core Software / Programming": {
        "skills": ["c", "c++", "java", "python", "data structures", "algorithms", "oop", "git"],
        "advice": "Practice data structures, problem solving, and object-oriented programming."
    }
}

def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + " "
    return text.lower()

st.title("🎯 Resume Skill Analysis & Career Recommender")
st.write("Upload a PDF resume to see matched skills, missing skills, and suggested roles.")

uploaded_pdf = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_pdf is not None:
    resume_text = read_pdf(uploaded_pdf)

    if not resume_text.strip():
        st.error("No readable text found in this PDF. Try a text-based PDF (like one exported from Google Docs or Word).")
    else:
        results = []
        for role, info in ROLES.items():
            matched = [s for s in info["skills"] if re.search(r'(?<![a-z0-9])' + re.escape(s) + r'(?![a-z0-9])', resume_text)]
            missing = [s for s in info["skills"] if s not in matched]
            score = int((len(matched) / len(info["skills"])) * 100)
            results.append((score, role, matched, missing, info["advice"]))

        results.sort(reverse=True)
        best_score, best_role, _, _, _ = results[0]

        st.success(f"Top Match: **{best_role}** ({best_score}% skill match)")

        for score, role, matched, missing, advice in results:
            st.subheader(f"{role} — {score}%")
            st.progress(score / 100)
            st.write("**Found skills:**", ", ".join(matched) if matched else "None detected")
            st.write("**Skills to add:**", ", ".join(missing) if missing else "All listed skills found!")
            st.caption(f"Next step: {advice}")
