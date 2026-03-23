import os
import requests
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "").strip()

class CloudTrainer:
    def __init__(self):
        if not OPENAI_API_KEY:
            raise ValueError("❌ No OpenAI API key found. Please set it in .env file.")
        self.api_key = OPENAI_API_KEY
        self.base_url = "https://api.openai.com/v1/chat/completions"

    def train_and_answer(self, question: str, lang="ta") -> str:
        """
        Sends the question to OpenAI API (cloud mode).
        """
        system_prompt = (
            f"You are a helpful tutor. Respond in {'Tamil' if lang=='ta' else 'English'} "
            f"using simple words for school students. Keep answers short and friendly."
        )

        headers = {"Authorization": f"Bearer {self.api_key}"}
        payload = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            "temperature": 0.4,
            "max_tokens": 300
        }

        try:
            response = requests.post(self.base_url, headers=headers, json=payload, timeout=20)
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"].strip()
        except Exception as e:
            return f"[Cloud Error] {str(e)}"
