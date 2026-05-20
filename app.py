import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
from pypdf import PdfReader
import os

# LOAD ENV VARIABLES
load_dotenv()

# OPENAI CLIENT
from openai import OpenAI

# TEMP TEST KEY (REMOVE LATER)
client = OpenAI(
    api_key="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"
)

# PAGE CONFIG
st.set_page_config(
    page_title="GLIM Interview Assistant",
    page_icon="🎓",
    layout="centered"
)

# TITLE
st.title("🎓 COACH YAAR")

st.markdown(
    "Generate personalized interview questions using your resume."
)

# SIDEBAR
st.sidebar.header("Student Inputs")

# DOMAIN INPUT
domain = st.sidebar.selectbox(
    "Choose Domain",
    [
        "Software Development",
        "Analytics",
        "Finance",
        "Marketing",
        "HR",
        "Data Science",
        "Operations",
    ]
),
Background = st.sidebar.selectbox(
    "Choose Your Background",
    [
        "Engineering",
        "B.Sc",
        "B.Com",
        "B.A",
        "Healthcare",
        "Diploma",
        "M.Sc",
        "B.Pharma"
    ]
),

# COMPANY INPUT
company = st.sidebar.selectbox(
    "Company Name",
    [
        "IBM",
        "TCS",
        "HCL",
        "ZS Associates",
        "Tiger Analytics",
        "Deloitte",
        "Accenture",
        "Cognizant",
        "Trinet",
        "Yash Technologies",
        "Incedo",
        "Waree Group"
    ]
),
    
    
experience = st.sidebar.number_input(
    "Years of Experience",
    min_value=0,
    max_value=6,
    step=1
)
Questions = st.sidebar.number_input(
    "Number of Questions",
    min_value=0,
    max_value=20,
    step=1
)

# FILE UPLOAD
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# PDF TEXT EXTRACTION
def extract_resume_text(file):

    reader = PdfReader(file)

    text = ""

    for page in reader.pages:

        content = page.extract_text()

        if content:
            text += content

    return text

# PROMPT TEMPLATE
def build_prompt_template(
    domain,
    company,
    experience,
    Background,
    Questions,
    resume_text
):

    prompt_template = f"""
    ROLE:
    You are an expert placement interviewer.

    CONTEXT:
    The candidate is applying for:
    - Domain: {domain}
    - Company: {company}
    - Background: {Background}
    - Questions: {Questions}
    - experience: {experience}

    RESUME:
    {resume_text}

    TASK:
    Generate the TOP  most probable interview questions according to questions selected.

    REQUIREMENTS:
    - Include technical questions
    - Include HR questions
    - Include company-specific questions
    - Questions should be based on resume projects and skills
    - Keep questions realistic and interview-style
    - Do NOT generate answers
    - Think for Great Lakes MBA interview
    - Two three questions on Guestimates and Case Study
    - Provide it separately as Technical, HR, Guestimates
    - Bold it for HR section questions heading only, Technical section questions heading and Guestimate section heading only 
    - Consider his Background and generate response accordingly
    - Provide with 2 lines answers to each questions asked
    OUTPUT FORMAT:
    Numbered list from 1 to number of questions selected
    """

    return prompt_template

# GPT RESPONSE
def generate_questions(prompt):

    response = client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional placement assistant."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

# BUTTON
if st.button("🚀 Generate Questions"):

    if not uploaded_file:

        st.warning("Please upload resume.")

    elif not company:

        st.warning("Please enter company name.")

    else:

        with st.spinner(
            "Analyzing resume and generating questions..."
        ):

            # EXTRACT TEXT
            resume_text = extract_resume_text(
                uploaded_file
            )

            # BUILD PROMPT
            prompt = build_prompt_template(
                domain,
                company,
                Background,
                experience,
                Questions,
                resume_text
            )

            # GPT GENERATION
            result = generate_questions(prompt)

        # SUCCESS MESSAGE
        st.success(
            "Interview Questions Generated Successfully!"
        )

        # OUTPUT
        st.subheader(
            "📌 Top Probable Interview Questions"
        )

        st.markdown(result)

        # DOWNLOAD BUTTON
        st.download_button(
            label="📥 Download Questions",
            data=result,
            file_name="interview_questions.txt",
            mime="text/plain"
        )