from fastapi import Depends, HTTPException, APIRouter
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import session
from potfolio.db.models import Profile
from potfolio.db.database import get_db
from potfolio.schema.schema import ProfileUpdate, ProfileCreate



async def create_profile_service(profile_data: ProfileCreate, db: session.Session):
    new_profile = Profile(**profile_data.model_dump())
    print(new_profile.email)

    check_email = db.query(Profile).filter(Profile.email == new_profile.email).first()
    print("Check email: ", check_email)

    if check_email:
        print("Email already exists")
        raise HTTPException(status_code=400, detail="Email already registered")

    try:
        db.add(new_profile)
        db.commit()
        db.refresh(new_profile)

    except IntegrityError:
        db.rollback()
        return None

    return new_profile


# update profileeee
async def update_profile_service(profile_id: int, profile_update: ProfileUpdate, db: session.Session):
    profile = db.query(Profile).filter(Profile.id == profile_id).first()

    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    update_profile = profile_update.model_dump(exclude_unset=True)

    for key, value in update_profile.items():
        setattr(profile,key, value)

    db.commit()
    db.refresh(profile)

    return profile

# get profile
async def get_profile_service(db: session.Session, profile_id: int | None = None):
    # print("Profile_ID: ",profile_id)
    if profile_id:
        profile = db.query(Profile).filter(Profile.id == profile_id).first()

        if not profile:
            raise HTTPException(status_code=404, detail="Profile not found")
        return profile

    get_profile = db.query(Profile).first()

    if get_profile is None:
        print("Something went wrong inside get-profile")
        raise HTTPException(status_code=404, detail="Profile not found")

    return get_profile
