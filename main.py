import openai
from pydantic import BaseModel, ValidationError
import json

class ContentPiece(BaseModel):
    title: str
    body: str
    tags: list[str]

class AIContentEngine:
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)

    def generate(self, topic: str, tone: str = "professional"):
        prompt = f"Generate a blog post about {topic} in a {tone} tone. Return ONLY JSON with keys: title, body, tags."
        
        response = self.client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=[{"role": "user", "content": prompt}],
            response_format={ "type": "json_object" }
        )
        
        try:
            data = json.loads(response.choices[0].message.content)
            return ContentPiece(**data)
        except ValidationError as e:
            return {"error": "Schema mismatch", "details": str(e)}

# Usage
# engine = AIContentEngine("your-api-key")
# print(engine.generate("Quantum Computing"))