from murf import Murf, ApiError
import logging

# Configure logging for this service
logger = logging.getLogger(__name__)

class TTSService:
    def __init__(self, api_key: str):
        if not api_key:
            logger.error("Murf AI API key is missing.")
            raise ValueError("Murf AI API key is required.")
        self.client = Murf(api_key=api_key)
        logger.info("TTSService (Murf AI) initialized.")

    def generate_speech(self, text: str, voice_id: str, audio_format: str = "MP3") -> str:
        """Generates speech using Murf AI and returns the audio URL."""
        try:
            logger.info(f"Generating speech with Murf AI for text: {text[:50]}...")
            
            # Handle Murf's 3000 character limit
            if len(text) > 3000:
                logger.warning("Text exceeds Murf's 3000 character limit. Truncating.")
                text = text[:3000] # Murf's API will handle truncation, but we can do it explicitly

            murf_response = self.client.text_to_speech.generate(
                text=text,
                voice_id=voice_id,
                format=audio_format
            )
            
            if not murf_response.audio_file:
                error_msg = "Murf AI did not return an audio_file URL."
                logger.error(error_msg)
                raise Exception(error_msg)

            logger.info(f"Murf AI speech generation successful. Audio URL: {murf_response.audio_file}")
            return murf_response.audio_file
        except ApiError as e:
            logger.error(f"Murf API error: Status Code: {e.status_code}, Body: {e.body}")
            raise # Re-raise the specific API error
        except Exception as e:
            logger.error(f"Error during Murf AI speech generation: {e}")
            raise # Re-raise the general exception
