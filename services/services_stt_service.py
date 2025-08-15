import assemblyai as aai
import logging
import os

# Configure logging for this service
logger = logging.getLogger(__name__)

class STTService:
    def __init__(self, api_key: str):
        if not api_key:
            logger.error("AssemblyAI API key is missing.")
            raise ValueError("AssemblyAI API key is required.")
        aai.settings.api_key = api_key
        self.transcriber = aai.Transcriber()
        logger.info("STTService (AssemblyAI) initialized.")

    def transcribe_audio(self, audio_filepath: str) -> str:
        """Transcribes an audio file using AssemblyAI."""
        try:
            logger.info(f"Transcribing audio file: {audio_filepath}")
            transcript = self.transcriber.transcribe(audio_filepath)

            if transcript.status == aai.TranscriptStatus.error:
                error_msg = f"AssemblyAI transcription error: {transcript.error}"
                logger.error(error_msg)
                raise Exception(error_msg)
            
            if not transcript.text:
                logger.warning("AssemblyAI returned empty transcription.")
                return "" # Return empty string if no text recognized

            logger.info(f"Transcription successful: {transcript.text[:50]}...") # Log first 50 chars
            return transcript.text
        except Exception as e:
            logger.error(f"Error during AssemblyAI transcription: {e}")
            raise # Re-raise the exception to be caught by the main handler
