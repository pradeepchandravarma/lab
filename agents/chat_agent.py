from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

class ChatAgent:
    def run(self, message: str) -> str:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0.5,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": message}
            ]
        )
        return resp.choices[0].message.content
