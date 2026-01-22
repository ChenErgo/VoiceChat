import os
import asyncio
from typing import Optional
import edge_tts
from fastapi import HTTPException
from app.config import settings
from app.utils import save_upload_file, get_file_path, get_file_url

# Try to import whisper, but make it optional
try:
    import whisper
    WHISPER_AVAILABLE = True
except ImportError:
    WHISPER_AVAILABLE = False


# Load Whisper model (lazy loading)
_whisper_model = None


def get_whisper_model():
    """Get or load Whisper model"""
    if not WHISPER_AVAILABLE:
        raise ImportError("openai-whisper is not installed. Install it with: pip install openai-whisper")
    
    global _whisper_model
    if _whisper_model is None:
        try:
            _whisper_model = whisper.load_model("base")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to load Whisper model: {str(e)}")
    return _whisper_model


async def speech_to_text(audio_file_path: str) -> str:
    """
    Convert speech audio file to text using OpenAI Whisper
    """
    if not WHISPER_AVAILABLE:
        raise HTTPException(
            status_code=501, 
            detail="Speech-to-text feature is not available. Please install openai-whisper: pip install openai-whisper"
        )
    
    try:
        model = get_whisper_model()
        
        # Run in thread pool to avoid blocking
        result = await asyncio.to_thread(
            model.transcribe,
            audio_file_path,
            language=None  # Auto-detect language
        )
        
        return result["text"].strip()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Speech to text failed: {str(e)}")


async def text_to_speech(text: str, voice: str = "en-US-AriaNeural") -> str:
    """
    Convert text to speech using Edge TTS
    Returns the relative path to the generated audio file
    """
    try:
        communicate = edge_tts.Communicate(text, voice)
        
        # Generate unique filename
        import uuid
        filename = f"{uuid.uuid4()}.mp3"
        folder_path = os.path.join(settings.upload_dir, "tts")
        os.makedirs(folder_path, exist_ok=True)
        file_path = os.path.join(folder_path, filename)
        
        # Save audio
        await communicate.save(file_path)
        
        # Return relative path
        relative_path = os.path.join("tts", filename)
        return relative_path
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Text to speech failed: {str(e)}")