import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
# Page Config
st.set_page_config(
    page_title="Freelancer Proposal Copilot",
    page_icon="💼"
)

st.title("💼 Freelancer Proposal Copilot")

# Access Control
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    password = st.text_input(
        "Enter Password",
        type="password"
    )

    if password == "admin123":
        st.session_state.logged_in = True
        st.rerun()
    elif password:
        st.error("Wrong Password")
        st.stop()

    st.stop()

# Refresh Button
if st.button("Refresh"):
    st.session_state.pop("resume", None)
    st.session_state.pop("job", None)
    st.session_state.history = []
    st.rerun()

# API Key
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# History
if "history" not in st.session_state:
    st.session_state.history = []

# Resume Upload
resume_file = st.file_uploader(
    "Upload Resume (.txt)",
    type=["txt"],
    key="resume"
)

# Job Description
job = st.text_area(
    "Enter Job Description",
    key="job"
)

# Analyze Button
if st.button("Analyze"):

    if resume_file and job:

        resume_text = resume_file.read().decode(
            "utf-8",
            errors="ignore"
        )

        # Matching and Missing Skills
        resume_words = set(resume_text.lower().split())
        job_words = set(job.lower().split())

        matching = resume_words & job_words
        missing = job_words - resume_words

        st.subheader("Matching Skills")
        st.write(matching)

        st.subheader("Missing Skills")
        st.write(missing)

        # Prompt Tuning
        prompt = f"""
        Write a professional freelancer proposal.

        Job Description:
        {job}

        Resume Details:
        {resume_text}

        Matching Skills:
        {matching}

        Instructions:
        - Keep it professional
        - Mention matching skills
        - Keep it short and clear
        """

        # AI Proposal Generation
        try:
            with st.spinner("Generating proposal..."):
                response = client.chat.completions.create(
                    model="allam-2-7b",
                    # model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

            proposal = response.choices[0].message.content

            st.success("Proposal generated successfully!")

            st.subheader("AI Generated Proposal")
            st.write(proposal)

            # Citation
            st.subheader("Citation")
            st.info("Source: Resume File + Job Description")

            # Save History
            st.session_state.history.append({
                "job": job,
                "proposal": proposal
            })

        except Exception as e:
            st.error("Error generating proposal")
            st.error(str(e))

    else:
        st.warning(
            "Please upload resume and enter job description"
        )

# History
st.subheader("📜 History")

if len(st.session_state.history) == 0:
    st.write("No history available")
else:
    for i, item in enumerate(
        reversed(st.session_state.history), 1
    ):
        with st.container():
            st.markdown(f"### Job {i}")
            st.write("Job Description:")
            st.info(item["job"])

            short_proposal = item["proposal"][:150]
            st.write("Proposal Preview:")
            st.success(short_proposal + "...")

            st.markdown("---")
