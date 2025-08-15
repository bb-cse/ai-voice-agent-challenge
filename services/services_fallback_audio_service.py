from gtts import gTTS
import uuid
import os
import logging

# Configure logging for this service
logger = logging.getLogger(__name__)

class FallbackAudioService:
    def __init__(self, audio_storage_dir: str):
        self.audio_storage_dir = audio_storage_dir
        if not os.path.exists(self.audio_storage_dir):
            os.makedirs(self.audio_storage_dir)
        logger.info(f"FallbackAudioService initialized. Storage: {audio_storage_dir}")

    def generate_audio(self, message: str) -> str:
        """Generates an MP3 audio file using gTTS for fallback responses."""
        try:
            logger.info(f"Generating fallback audio for message: {message[:50]}...")
            tts = gTTS(text=message, lang='en')
            filename = f"fallback_{uuid.uuid4()}.mp3"
            output_filepath = os.path.join(self.audio_storage_dir, filename)
            tts.save(output_filepath)
            audio_url = f"/audio_storage/{filename}" # Assuming Flask serves from this path
            logger.info(f"Fallback audio generated: {audio_url}")
            return audio_url
        except Exception as e:
            logger.error(f"CRITICAL ERROR: Could not generate fallback audio: {e}")
            return None # Indicate failure to generate fallback audio
