import subprocess


def generate_llm_explanation(clinical_summary, mode="Patient Mode"):
    """
    Uses local Ollama Llama 3.2 to generate an explanation.
    No OpenAI API key required.
    """

    if mode == "Doctor Mode":
        prompt = f"""
You are an ophthalmology clinical decision-support assistant.

Use the clinical summary below to provide:
1. Concise clinical interpretation
2. Key reasoning
3. Suggested next steps

Avoid making a definitive diagnosis.

Clinical Summary:
{clinical_summary}
"""
    else:
        prompt = f"""
You are a patient education assistant.

Use the clinical summary below to explain:
1. What the findings may mean
2. Why follow-up may matter
3. What the patient should do next

Use simple language. Do not diagnose.

Clinical Summary:
{clinical_summary}
"""

    result = subprocess.run(
        ["ollama", "run", "llama3.2", prompt],
        capture_output=True,
        text=True,
        encoding="utf-8"
    )

    if result.returncode != 0:
        return "LLM explanation unavailable. Please ensure Ollama is running and llama3.2 is installed."

    return result.stdout.strip()