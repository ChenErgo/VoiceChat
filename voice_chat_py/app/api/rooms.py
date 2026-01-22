from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import Room, RoomMember, User
from app.schemas import RoomCreate, RoomResponse, RoomMemberResponse
from app.auth import get_current_active_user

router = APIRouter(prefix="/rooms", tags=["rooms"])


@router.post("/", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
async def create_room(
    room: RoomCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create a new room"""
    db_room = Room(
        name=room.name,
        description=room.description,
        is_private=room.is_private,
        owner_id=current_user.id
    )
    db.add(db_room)
    db.commit()
    db.refresh(db_room)

    # Add owner as member
    member = RoomMember(room_id=db_room.id, user_id=current_user.id)
    db.add(member)
    db.commit()

    # Return RoomResponse with member_count
    member_count = db.query(RoomMember).filter(RoomMember.room_id == db_room.id).count()

    room_dict = {
        "id": db_room.id,
        "name": db_room.name,
        "description": db_room.description,
        "is_private": db_room.is_private,
        "owner_id": db_room.owner_id,
        "created_at": db_room.created_at,
        "member_count": member_count
    }

    return RoomResponse(**room_dict)


@router.get("/", response_model=List[RoomResponse])
async def get_rooms(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get list of rooms"""
    # Get rooms with member count
    rooms = db.query(
        Room,
        func.count(RoomMember.id).label('member_count')
    ).outerjoin(
        RoomMember, Room.id == RoomMember.room_id
    ).group_by(
        Room.id
    ).offset(skip).limit(limit).all()
    
    result = []
    for room, member_count in rooms:
        room_dict = {
            "id": room.id,
            "name": room.name,
            "description": room.description,
            "is_private": room.is_private,
            "owner_id": room.owner_id,
            "created_at": room.created_at,
            "member_count": member_count
        }
        result.append(RoomResponse(**room_dict))
    
    return result


@router.get("/{room_id}", response_model=RoomResponse)
async def get_room(
    room_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get room by ID"""
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found"
        )
    
    # Get member count
    member_count = db.query(RoomMember).filter(RoomMember.room_id == room_id).count()
    
    room_dict = {
        "id": room.id,
        "name": room.name,
        "description": room.description,
        "is_private": room.is_private,
        "owner_id": room.owner_id,
        "created_at": room.created_at,
        "member_count": member_count
    }
    
    return RoomResponse(**room_dict)


@router.post("/{room_id}/join", response_model=RoomMemberResponse)
async def join_room(
    room_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Join a room"""
    # Check if room exists
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found"
        )

    # Check if already a member
    existing_member = db.query(RoomMember).filter(
        RoomMember.room_id == room_id,
        RoomMember.user_id == current_user.id
    ).first()

    if existing_member:
        # User is already a member, return success
        return RoomMemberResponse(
            id=existing_member.id,
            user_id=existing_member.user_id,
            room_id=existing_member.room_id,
            joined_at=existing_member.joined_at,
            username=current_user.username
        )

    # Add as member
    member = RoomMember(room_id=room_id, user_id=current_user.id)
    db.add(member)
    db.commit()
    db.refresh(member)

    return RoomMemberResponse(
        id=member.id,
        user_id=member.user_id,
        room_id=member.room_id,
        joined_at=member.joined_at,
        username=current_user.username
    )


@router.post("/{room_id}/leave")
async def leave_room(
    room_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Leave a room"""
    member = db.query(RoomMember).filter(
        RoomMember.room_id == room_id,
        RoomMember.user_id == current_user.id
    ).first()
    
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Not a member of this room"
        )
    
    db.delete(member)
    db.commit()
    
    return {"message": "Left room successfully"}


@router.get("/{room_id}/members", response_model=List[RoomMemberResponse])
async def get_room_members(
    room_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get room members"""
    members = db.query(RoomMember, User).join(
        User, RoomMember.user_id == User.id
    ).filter(
        RoomMember.room_id == room_id
    ).all()
    
    result = []
    for member, user in members:
        result.append(RoomMemberResponse(
            id=member.id,
            user_id=member.user_id,
            room_id=member.room_id,
            joined_at=member.joined_at,
            username=user.username
        ))
    
    return result