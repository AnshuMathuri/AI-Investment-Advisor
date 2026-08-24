from langchain_groq import ChatGroq

from config.settings import Settings


class GroqLLMClient:

    def __init__(self):

        self.settings = Settings()

        self.llm = ChatGroq(
            groq_api_key=self.settings.GROQ_API_KEY,
            model_name=self.settings.GROQ_MODEL,
            temperature=0.2,
            max_tokens=1024
        )

    def generate(self, prompt: str):

        response = self.llm.invoke(prompt)

        return response.content