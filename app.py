import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API client (secure)
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found. Please set it in environment variables.")

client = Groq(api_key=api_key)


def ask_ai(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a senior QA engineer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {e}"


# UI
st.title("🤖 AI QA Agent")

req = st.text_area("Enter Requirement")

if st.button("Generate Test Analysis"):
    if req:
        st.write("### 🧪 Test Cases")
        tc_prompt = f"Generate test cases for: {req}"
        st.write(ask_ai(tc_prompt))

        st.write("### ⚠️ Risks")
        risk_prompt = f"Identify risks for: {req}"
        st.write(ask_ai(risk_prompt))

        st.write("### 🎯 Strategy")
        strategy_prompt = f"Suggest testing strategy for: {req}"
        st.write(ask_ai(strategy_prompt))
    else:
        st.warning("Please enter a requirement")