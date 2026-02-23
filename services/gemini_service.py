from google import genai
from config.settings import GOOGLE_API_KEY, MODEL_NAME
from utils.logger import logger
import time

class GeminiService:

    def __init__(self):
        self.client = genai.Client(api_key=GOOGLE_API_KEY)

    def generate_response(self, prompt: str) -> str:
        try:
            response = self.client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            logger.info("Gemini API call successful")
            return response.text

        except Exception as e:
            logger.error(f"Gemini API Error: {str(e)}")
            time.sleep(1)
            return "⚠ Sorry, I’m experiencing technical issues. Please try again later."