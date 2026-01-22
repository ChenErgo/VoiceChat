from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Message, User
from app.schemas import MessageCreate, MessageResponse
from app.auth import get_current_active_user
from app.utils import save_upload_file, get_file_url

router = APIRouter(prefix="/messages", tags=["messages"])


@router.post("/", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
async def create_message(
    content: Optional[str] = Form(None),
    message_type: str = Form("text"),
    receiver_id: Optional[int] = Form(None),
    room_id: Optional[int] = Form(None),
    voice_file: Optional[UploadFile] = File(None),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create a new message (text or voice)"""
    # Validate message type
    if message_type not in ["text", "voice"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid message type. Must be 'text' or 'voice'"
        )
    
    # Validate that either receiver_id or room_id is provided
    if not receiver_id and not room_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Either receiver_id or room_id must be provided"
        )
    
    # Handle voice message
    voice_url = None
    if message_type == "voice":
        if not voice_file:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Voice file is required for voice messages"
            )
        voice_url = await save_upload_file(voice_file, "voice_messages")
        voice_url = get_file_url(voice_url)
    
    # Create message
    db_message = Message(
        sender_id=current_user.id,
        receiver_id=receiver_id,
        room_id=room_id,
        content=content,
        voice_url=voice_url,
        message_type=message_type
    )
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    
    return MessageResponse(
        id=db_message.id,
        sender_id=db_message.sender_id,
        sender_username=current_user.username,
        receiver_id=db_message.receiver_id,
        room_id=db_message.room_id,
        content=db_message.content,
        voice_url=db_message.voice_url,
        message_type=db_message.message_type,
        is_read=db_message.is_read,
        created_at=db_message.created_at
    )


@router.get("/direct/{user_id}", response_model=List[MessageResponse])
async def get_direct_messages(
    user_id: int,
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get direct messages between current user and another user"""
    messages = db.query(Message).filter(
        ((Message.sender_id == current_user.id) & (Message.receiver_id == user_id)) |
        ((Message.sender_id == user_id) & (Message.receiver_id == current_user.id))
    ).order_by(Message.created_at.desc()).offset(skip).limit(limit).all()
    
    # Get sender usernames
    result = []
    for msg in messages:
        sender = db.query(User).filter(User.id == msg.sender_id).first()
        result.append(MessageResponse(
            id=msg.id,
            sender_id=msg.sender_id,
            sender_username=sender.username if sender else "Unknown",
            receiver_id=msg.receiver_id,
            room_id=msg.room_id,
            content=msg.content,
            voice_url=msg.voice_url,
            message_type=msg.message_type,
            is_read=msg.is_read,
            created_at=msg.created_at
        ))
    
    return result


@router.get("/room/{room_id}", response_model=List[MessageResponse])
async def get_room_messages(
    room_id: int,
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get messages in a room"""
    messages = db.query(Message).filter(
        Message.room_id == room_id
    ).order_by(Message.created_at.desc()).offset(skip).limit(limit).all()
    
    # Get sender usernames
    result = []
    for msg in messages:
        sender = db.query(User).filter(User.id == msg.sender_id).first()
        result.append(MessageResponse(
            id=msg.id,
            sender_id=msg.sender_id,
            sender_username=sender.username if sender else "Unknown",
            receiver_id=msg.receiver_id,
            room_id=msg.room_id,
            content=msg.content,
            voice_url=msg.voice_url,
            message_type=msg.message_type,
            is_read=msg.is_read,
            created_at=msg.created_at
        ))
    
    return result