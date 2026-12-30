from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db
from app.models import Member
from app.schemas import MemberCreate, MemberResponse, MemberUpdate

router = APIRouter(
    prefix= "/members",
    tags= ["Members"]
)

@router.post("/", response_model= MemberResponse , status_code= 201)
def create_member(member_data:MemberCreate , db : Session= Depends(get_db)):
    new_member = Member(
        name = member_data.name,
        email = member_data.email
    )
    db.add(new_member)
    db.commit()
    db.refresh(new_member)
    return new_member

@router.get("/" , response_model= list[MemberResponse])
def get_members(db: Session = Depends(get_db)):
    result = db.scalars(select(Member)).all()
    return result

@router.get("/{member_id}", response_model= MemberResponse)
def get_member(member_id :int ,db: Session= Depends(get_db)):
    member = db.get(Member, member_id )
    if member is None:
        raise HTTPException(
            status_code= 404,
            detail="Member not found"
        )
    return member

@router.put("/{member_id}", response_model= MemberResponse)
def update_member(member_id: int, member_data : MemberUpdate, db: Session= Depends(get_db)):
    member = db.get(Member, member_id)
    if member is None :
        raise HTTPException(
            status_code= 404,
            detail="member not found"
        )
    member.name = member_data.name
    member.email = member_data.email

    db.commit()
    db.refresh(member)
    return member

@router.delete("/{member_id}")
def delete_member(member_id: int, db: Session= Depends(get_db)):
    member = db.get(Member, member_id)

    if member is None:
        raise HTTPException(
            status_code= 404,
            detail="member not found"
        )

    db.delete(member)
    db.commit()
    return {"message": "member deleted successfully"}