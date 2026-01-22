from typing import Dict, Set
from fastapi import WebSocket, WebSocketDisconnect, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Room, RoomMember
from app.auth import get_current_user
import json


class ConnectionManager:
    def __init__(self):
        # Store active connections: {user_id: websocket}
        self.active_connections: Dict[int, WebSocket] = {}
        # Store room memberships: {room_id: set(user_ids)}
        self.room_members: Dict[int, Set[int]] = {}

    async def connect(self, websocket: WebSocket, user_id: int):
        await websocket.accept()
        self.active_connections[user_id] = websocket

    def disconnect(self, user_id: int):
        if user_id in self.active_connections:
            del self.active_connections[user_id]
        
        # Remove user from all rooms
        for room_id in list(self.room_members.keys()):
            if user_id in self.room_members[room_id]:
                self.room_members[room_id].remove(user_id)
                if not self.room_members[room_id]:
                    del self.room_members[room_id]

    async def join_room(self, user_id: int, room_id: int):
        if room_id not in self.room_members:
            self.room_members[room_id] = set()
        self.room_members[room_id].add(user_id)

    async def leave_room(self, user_id: int, room_id: int):
        if room_id in self.room_members:
            self.room_members[room_id].discard(user_id)
            if not self.room_members[room_id]:
                del self.room_members[room_id]

    async def send_to_user(self, user_id: int, message: dict):
        if user_id in self.active_connections:
            websocket = self.active_connections[user_id]
            try:
                await websocket.send_json(message)
            except:
                # Connection might be closed, remove it
                self.disconnect(user_id)

    async def broadcast_to_room(self, room_id: int, message: dict, exclude_user_id: int = None):
        if room_id in self.room_members:
            for user_id in self.room_members[room_id]:
                if exclude_user_id and user_id == exclude_user_id:
                    continue
                await self.send_to_user(user_id, message)

    async def broadcast_to_all(self, message: dict):
        for user_id in self.active_connections:
            await self.send_to_user(user_id, message)


manager = ConnectionManager()


async def websocket_endpoint(
    websocket: WebSocket,
    token: str = Query(...),
    db: Session = Depends(get_db)
):
    """WebSocket endpoint for real-time communication"""
    # Authenticate user
    try:
        current_user = await get_current_user(token, db)
    except Exception as e:
        await websocket.close(code=1008, reason="Invalid token")
        return

    # Connect user
    await manager.connect(websocket, current_user.id)
    
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_json()
            
            message_type = data.get("type")
            
            if message_type == "join_room":
                room_id = data.get("room_id")
                await manager.join_room(current_user.id, room_id)
                
                # Notify others in the room
                await manager.broadcast_to_room(
                    room_id,
                    {
                        "type": "user_joined",
                        "user_id": current_user.id,
                        "username": current_user.username,
                        "room_id": room_id
                    },
                    exclude_user_id=current_user.id
                )
            
            elif message_type == "leave_room":
                room_id = data.get("room_id")
                await manager.leave_room(current_user.id, room_id)
                
                # Notify others in the room
                await manager.broadcast_to_room(
                    room_id,
                    {
                        "type": "user_left",
                        "user_id": current_user.id,
                        "username": current_user.username,
                        "room_id": room_id
                    },
                    exclude_user_id=current_user.id
                )
            
            elif message_type == "voice_call":
                # Handle voice call signaling
                room_id = data.get("room_id")
                signal_data = data.get("data", {})
                
                await manager.broadcast_to_room(
                    room_id,
                    {
                        "type": "voice_call",
                        "sender_id": current_user.id,
                        "sender_username": current_user.username,
                        "room_id": room_id,
                        "data": signal_data
                    },
                    exclude_user_id=current_user.id
                )
            
            elif message_type == "chat_message":
                # Broadcast chat message
                room_id = data.get("room_id")
                content = data.get("content")
                
                await manager.broadcast_to_room(
                    room_id,
                    {
                        "type": "chat_message",
                        "sender_id": current_user.id,
                        "sender_username": current_user.username,
                        "room_id": room_id,
                        "content": content
                    }
                )
            
            elif message_type == "typing":
                # Broadcast typing indicator
                room_id = data.get("room_id")
                is_typing = data.get("is_typing", False)
                
                await manager.broadcast_to_room(
                    room_id,
                    {
                        "type": "typing",
                        "user_id": current_user.id,
                        "username": current_user.username,
                        "room_id": room_id,
                        "is_typing": is_typing
                    },
                    exclude_user_id=current_user.id
                )
            
            elif message_type == "direct_message":
                # Send direct message to specific user
                receiver_id = data.get("receiver_id")
                content = data.get("content")
                
                await manager.send_to_user(
                    receiver_id,
                    {
                        "type": "direct_message",
                        "sender_id": current_user.id,
                        "sender_username": current_user.username,
                        "content": content
                    }
                )
    
    except WebSocketDisconnect:
        manager.disconnect(current_user.id)
    except Exception as e:
        manager.disconnect(current_user.id)