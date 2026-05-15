from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_llm_explanation(clinical_summary, mode="Patient Mode"):
    """
    Uses an LLM to generate a patient-friendly or doctor-style explanation
    based on structured clinical outputs.
    """

    if mode == "Doctor Mode":
        system_prompt = (
            "You are an ophthalmology clinical decision-support assistant. "
            "Provide a concise clinical interpretation, differential considerations, "
            "and suggested next steps."
        )
    else:
        system_prompt = (
            "You are a patient education assistant. "
            "Explain the findings in simple, reassuring language without diagnosing."
        )

    user_prompt = f"""
Clinical Summary:
{clinical_summary}

Provide:
1. Explanation
2. Why this matters
3. Recommended next steps
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content