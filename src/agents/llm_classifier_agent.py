import subprocess


def classify_with_llm(text, task="symptom triage", mode="Patient Mode"):
    """
    Uses local Ollama Llama 3.2 to classify clinical text.
    This is an actual LLM call, not rule-based matching.
    """

    prompt = f"""
You are an eyecare clinical decision-support assistant.

Mode: {mode}
Task: {task}

Analyze the text below and return a structured clinical classification.

Do NOT provide a definitive diagnosis.
Focus on triage, clinical concern, and safe next steps.

Return your answer in this format:

Classification:
Urgency:
Key Findings:
Reasoning:
Recommended Next Step:

Text:
{text}
"""

    try:
        result = subprocess.run(
            ["ollama", "run", "llama3.2", prompt],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=90
        )

        if result.returncode != 0:
            return "LLM classification unavailable. Ollama returned an error."

        return result.stdout.strip()

    except subprocess.TimeoutExpired:
        return "LLM classification timed out. Please try again."
    except Exception as e:
        return f"LLM classification error: {str(e)}"