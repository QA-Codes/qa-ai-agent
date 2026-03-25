import os
from groq import Groq


# 🔐 Fetch API key from environment variable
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
        print("\n⚠️ AI failed:", e)
        return "Fallback: Unable to fetch AI response."


def qa_agent():
    req = input("Enter requirement: ")

    print("\n[Analyzing Requirement with AI...]")

    # 🔹 Test Cases
    tc_prompt = f"""
    Generate detailed functional, negative, and edge test cases for:
    {req}
    Provide in structured format.
    """
    test_cases = ask_ai(tc_prompt)

    # 🔹 Risks
    risk_prompt = f"""
    Identify all possible risks, bugs, and failure scenarios for:
    {req}
    """
    risks = ask_ai(risk_prompt)

    # 🔹 Strategy
    strategy_prompt = f"""
    Suggest a complete testing strategy for:
    {req}
    Include UI, API, performance, and security testing.
    """
    strategy = ask_ai(strategy_prompt)

    # 🔹 Output
    print("\n========== TEST CASES ==========")
    print(test_cases)

    print("\n========== RISKS ==========")
    print(risks)

    print("\n========== STRATEGY ==========")
    print(strategy)


# Run agent
qa_agent()