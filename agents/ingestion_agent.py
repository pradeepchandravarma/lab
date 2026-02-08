import json
from openai import OpenAI
from schemas import ExperimentInsert

client = OpenAI()

SYSTEM_PROMPT = """
You are a data ingestion agent.

Database schema:
- experiment_1(experiment_id, experiment_date, x_value, y_value)
- experiment_2(experiment_id, experiment_date, x_value, y_value)

Rules:
- Choose exactly one table
- Output valid JSON only
- Dates must be YYYY-MM-DD
"""

class IngestionAgent:
    def run(self, user_input: str) -> ExperimentInsert:
        user_input = user_input.strip()

        # 1️⃣ JSON-first
        try:
            data = json.loads(user_input)
            return ExperimentInsert(**data)
        except json.JSONDecodeError:
            pass
        except Exception as e:
            raise ValueError(f"Invalid JSON payload: {e}")

        # 2️⃣ LLM fallback
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_input}
            ]
        )

        content = response.choices[0].message.content
        if not content:
            raise RuntimeError("LLM returned empty output")

        try:
            return ExperimentInsert(**json.loads(content))
        except Exception as e:
            raise ValueError(f"LLM output was not valid JSON: {e}")
