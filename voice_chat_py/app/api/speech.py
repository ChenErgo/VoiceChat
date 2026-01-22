from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import SpeechToTextResponse, TextToSpeechRequest, TextToSpeechResponse
from app.auth import get_current_active_user
from app.speech import speech_to_text, text_to_speech
from app.utils import save_upload_file, get_file_url

router = APIRouter(prefix="/speech", tags=["speech"])


@router.post("/speech-to-text", response_model=SpeechToTextResponse)
async def convert_speech_to_text(
    audio_file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Convert speech audio to text"""
    # Save uploaded file
    voice_path = await save_upload_file(audio_file, "temp_speech")
    
    try:
        # Convert to text
        text = await speech_to_text(f"./uploads/{voice_path}")
        
        return SpeechToTextResponse(text=text)
    finally:
        # Clean up temp file
        import os
        try:
            os.remove(f"./uploads/{voice_path}")
        except:
            pass


@router.post("/text-to-speech", response_model=TextToSpeechResponse)
async def convert_text_to_speech(
    request: TextToSpeechRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Convert text to speech"""
    # Convert text to speech
    audio_path = await text_to_speech(request.text, request.voice)
    
    return TextToSpeechResponse(audio_url=get_file_url(audio_path))