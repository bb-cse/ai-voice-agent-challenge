import google.generativeai as genai
import logging

# Configure logging for this service
logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self, api_key: str, model_name: str = 'models/gemini-1.5-flash'):
        if not api_key:
            logger.error("Gemini API key is missing.")
            raise ValueError("Gemini API key is required.")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)
        logger.info(f"LLMService (Gemini {model_name}) initialized.")
        self._list_available_models() # Log available models on startup

    def _list_available_models(self):
        """Internal method to log available Gemini models."""
        logger.info("\n--- Available Gemini Models (from LLMService) ---")
        try:
            for m in genai.list_models():
                if 'generateContent' in m.supported_generation_methods:
                    logger.info(f"  Model Name: {m.name}")
                    logger.info(f"    Description: {m.description}")
                    logger.info(f"    Supported Methods: {m.supported_generation_methods}")
                    logger.info("-" * 30)
        except Exception as e:
            logger.error(f"Error listing Gemini models: {e}")
        logger.info("--------------------------------------------------\n")

    def get_llm_response(self, chat_history: list) -> str:
        """Sends chat history to Gemini and returns the LLM's text response."""
        try:
            logger.info(f"Sending chat history to LLM. History length: {len(chat_history)}")
            response = self.model.generate_content(chat_history)
            
            if not response.text:
                logger.warning("Gemini returned empty text response.")
                return "" # Return empty string if no text generated

            logger.info(f"Gemini LLM response successful: {response.text[:50]}...")
            return response.text
        except Exception as e:
            logger.error(f"Error during Gemini LLM generation: {e}")
            raise # Re-raise the exception
