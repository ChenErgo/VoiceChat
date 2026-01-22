import os
import uuid
from typing import Optional
from fastapi import UploadFile, HTTPException
from app.config import settings


def ensure_upload_dir():
    """Ensure upload directory exists"""
    os.makedirs(settings.upload_dir, exist_ok=True)


async def save_upload_file(upload_file: UploadFile, subfolder: str = "voice") -> str:
    """
    Save uploaded file to disk
    Returns the relative path to the saved file
    """
    ensure_upload_dir()
    
    # Create subfolder if needed
    folder_path = os.path.join(settings.upload_dir, subfolder)
    os.makedirs(folder_path, exist_ok=True)
    
    # Generate unique filename
    file_extension = os.path.splitext(upload_file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(folder_path, unique_filename)
    
    # Save file
    try:
        contents = await upload_file.read()
        with open(file_path, "wb") as f:
            f.write(contents)
        
        # Return relative path for URL generation
        relative_path = os.path.join(subfolder, unique_filename)
        return relative_path
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")


def get_file_url(relative_path: str) -> str:
    """Generate full URL for a file"""
    return f"/api/files/{relative_path}"


def get_file_path(relative_path: str) -> str:
    """Get absolute file path from relative path"""
    return os.path.join(settings.upload_dir, relative_path)


def delete_file(relative_path: str) -> bool:
    """Delete a file from disk"""
    try:
        file_path = get_file_path(relative_path)
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
        return False
    except Exception:
        return False