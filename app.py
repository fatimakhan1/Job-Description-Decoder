# app.py -- Job Description Decoder
# Powered by Groq + LLaMA 3  |  Built at DataYard

import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="Job Description Decoder",
    page_icon="🔍",
    layout="centered"
)

st.title("🔍 Job Description Decoder")
st.caption("Powered by LLaMA 3 via Groq")
st.divider()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

mode = st.select_slider(
    "Decode Mode",
    options=["Surface Read", "Read Between the Lines", "Red Flags", "Full Decode"],
    value="Read Between the Lines"
)

PROMPTS = {
    "Surface Read": """You are a career advisor. Give a straightforward summary
of what this job description is asking for. What is the role, who are they
looking for, and what will the person actually be doing day to day.
Keep it simple and clear.""",

    "Read Between the Lines": """You are a career advisor who has written and
analysed thousands of job descriptions. Decode what the posting is really
looking for beyond the corporate language. What skills and traits actually
matter here even if not stated directly. Tell the candidate what kind of
person and work style will thrive in this role.""",

    "Red Flags": """You are a brutally honest career advisor. Read this job
description and identify every red flag. Look for: unrealistic expectations,
vague responsibilities, signs of poor culture, overloaded roles, low pay
signals, and anything that suggests this job might be a bad experience.
Be direct. The candidate needs to know what they are walking into.""",

    "Full Decode": """You are a senior career advisor who has written and
analysed thousands of job descriptions. Give a complete breakdown:
1. What they say vs what they actually mean
2. The three most important things to highlight in an application
3. Any red flags or concerns
4. The type of person who will thrive here
5. One honest overall verdict on whether this role is worth applying for.
Be specific, direct, and useful."""
}

jd = st.text_area(
    "Paste the job description here",
    height=300,
    placeholder="We are looking for a passionate self-starter..."
)

if st.button("Decode", type="primary", use_container_width=True):
    if not jd.strip():
        st.warning("Paste a job description first.")
    else:
        with st.spinner("Decoding..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": PROMPTS[mode]},
                    {"role": "user", "content": f"Decode this job description:\n\n{jd}"}
                ]
            )
            result = response.choices[0].message.content

        st.divider()
        st.subheader(f"{mode}")
        st.write(result)
        st.divider()

st.divider()
st.caption("Built at DataYard  |  Powered by Groq + LLaMA 3")
