import os
from dotenv import load_dotenv
from openai import OpenAI

class LLMService:
    def __init__(self):
        load_dotenv(override=True)
        if not os.getenv("OPENAI_API_KEY"):
            raise ValueError("OPENAI_API_KEY is not set.")
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = os.getenv("OPENAI_MODEL", "gpt-5-mini")
        
        
    def generate_answer(self,question: str,context: str) -> str:
        prompt = f"""
            You are Atlas, an AI Resume Assistant.
            
            Answer ONLY using the provided resume context.
            
            Do not make assumptions or fabricate information.

            If the answer cannot be found in the provided context,
            respond with:
            "I couldn't find that information in the uploaded resume."
                        
            Context: {context}
            
            Question: {question}
            
            Answer:
            """
        
        response = self.client.responses.create(
            model=self.model,
            input=prompt
        )
        
        return response.output_text
        