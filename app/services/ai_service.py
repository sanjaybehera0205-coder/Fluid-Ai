import os
import json
import re
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Fallback logic to analyze the user's question if the LLM fails or returns an error
def fallback_analyze(question: str):
    q = question.lower()

    emp_match = re.search(r"e\d{3}", q)

    if "employee" in q or emp_match:
        return {
            "intent": "fetch_employee",
            "employee_id": emp_match.group().upper() if emp_match else None,
            "issue": None,
            "source": "fallback"
        }

    if "ticket" in q or "not working" in q or "issue" in q:
        issue = q.replace("create ticket", "").replace("raise ticket", "")
        issue = issue.replace("ticket", "").replace("for", "").strip()

        return {
            "intent": "create_ticket",
            "employee_id": None,
            "issue": issue if issue else None,
            "source": "fallback"
        }

    return {
        "intent": "unknown",
        "employee_id": None,
        "issue": None,
        "source": "fallback"
    }

# Analyze the user's question using the LLM and return the intent and relevant data
def analyze_question(question: str):

    # print("User Question:")
    # print(question)

    prompt = f"""
        You are an enterprise AI assistant.

        Return ONLY valid JSON.

        Possible intents:
        1. fetch_employee
        2. create_ticket
        3. unknown

        JSON format:
        {{
        "intent": "fetch_employee | create_ticket | unknown",
        "employee_id": "employee id if available else null",
        "issue": "ticket issue if available else null"
        }}

        Question:
        {question}
        """

    # print("\nSending Prompt to LLM...\n")

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "You are an enterprise AI assistant. Return only valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        text = response.choices[0].message.content.strip()

        # print("\nllm Raw Response:")
        # print(text)

        if text.startswith("```json"):
            text = text.replace("```json", "").replace("```", "").strip()

        elif text.startswith("```"):
            text = text.replace("```", "").strip()

        result = json.loads(text)

        # print("\nparsed JSON:")
        # print(result)

        result["source"] = "groq"

        return result

    except Exception as e:

        # print("\nllm  error")
        # print(e)

        # print("\nsuing fallback Logic...")

        return fallback_analyze(question)