# Freelancer Proposal Copilot

A Streamlit application that compares a resume with a job description, identifies matching and missing skills, and generates an AI-powered freelancer proposal using the Groq API.

## Features

- Resume upload (.txt)
- Job description input
- Matching skill detection
- Missing skill detection
- AI-generated freelancer proposal
- Citation display
- Proposal history
- Refresh/reset
- Password-based access control
- Loading and success messages

## Technologies

- Python
- Streamlit
- Groq API
- Llama 3.3 70B Versatile

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Rename `.env.example` to `.env`.

3. Replace:

```bash
YOUR_GROQ_API_KEY
```

with your Groq API key.

4. Run:

```bash
streamlit run app.py
```

## Login

Default project password:

`admin123`

Change it in the code if required.

## TO-DO

1. pass pdf files instead of txt files
2. make job description  optional upload as text file
3. make ui better with react frameworks and backend with flask