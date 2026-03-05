import os
import sys
from dotenv import load_dotenv

from langchain_groq import ChatGroq

class LLMLoader:
    def __init__(self):
        load_dotenv() 
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables.")

    def get_model(self):
        llm = ChatGroq(
            model = model_name,
            api_key = self.api_keys["GROQ_API_KEY"],
            temperature = temperature
        )
