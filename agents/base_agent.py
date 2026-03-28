import re

class BaseAgent:
    def __init__(self):
        from langchain_google_genai import ChatGoogleGenerativeAI
        from config.settings import GEMINI_API_KEY, GEMINI_MODEL

        self.llm = ChatGoogleGenerativeAI(
            model=GEMINI_MODEL,
            google_api_key=GEMINI_API_KEY,
            temperature=0
        )

    def run_prompt(self, prompt: str):
        response = self.llm.invoke(prompt)
        text = response.content.strip()

        # 🔥 Remove markdown ```json ```
        text = re.sub(r"```json|```", "", text).strip()

        return text