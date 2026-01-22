from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from app.auth import get_current_active_user
from app.utils import get_file_path
import os

router = APIRouter(prefix="/files", tags=["files"])


@router.get("/{file_path:path}")
async def get_file(
    file_path: str,
    current_user=Depends(get_current_active_user)
):
    """Get uploaded file"""
    # Security check: prevent directory traversal
    if ".." in file_path or file_path.startswith("/"):
        raise HTTPException(status_code=400, detail="Invalid file path")
    
    file_path = get_file_path(file_path)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(file_path)