from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# User Schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(UserBase):
    id: int
    avatar_url: Optional[str] = None
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


# Room Schemas
class RoomBase(BaseModel):
    name: str
    description: Optional[str] = None
    is_private: bool = False


class RoomCreate(RoomBase):
    pass


class RoomResponse(RoomBase):
    id: int
    owner_id: int
    created_at: datetime
    member_count: Optional[int] = 0

    class Config:
        from_attributes = True


class RoomMemberResponse(BaseModel):
    id: int
    user_id: int
    room_id: int
    joined_at: datetime
    username: Optional[str] = None

    class Config:
        from_attributes = True


# Message Schemas
class MessageBase(BaseModel):
    content: Optional[str] = None
    message_type: str = "text"


class MessageCreate(MessageBase):
    receiver_id: Optional[int] = None
    room_id: Optional[int] = None


class MessageResponse(MessageBase):
    id: int
    sender_id: int
    sender_username: Optional[str] = None
    receiver_id: Optional[int] = None
    room_id: Optional[int] = None
    voice_url: Optional[str] = None
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True


# WebSocket Schemas
class WebSocketMessage(BaseModel):
    type: str  # text, voice, join, leave, typing
    content: Optional[str] = None
    voice_url: Optional[str] = None
    room_id: Optional[int] = None
    receiver_id: Optional[int] = None
    sender_id: int
    sender_username: str


# Speech Schemas
class SpeechToTextRequest(BaseModel):
    audio_url: str


class SpeechToTextResponse(BaseModel):
    text: str


class TextToSpeechRequest(BaseModel):
    text: str
    voice: Optional[str] = "en-US-AriaNeural"


class TextToSpeechResponse(BaseModel):
    audio_url: str