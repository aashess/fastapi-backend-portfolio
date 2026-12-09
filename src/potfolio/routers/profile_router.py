from requests import status_codes
from sqlalchemy.orm import session

from potfolio.services.profile_service import update_profile_service, create_profile_service, get_profile_service
from fastapi import APIRouter, Depends, HTTPException, Request
from potfolio.db.database import get_db
from potfolio.db.models import Profile
from potfolio.schema.schema import ProfileCreate, ProfileUpdate

router = APIRouter()

# create profile
@router.post("/", status_code=200)
async def create_profile(profile_data: ProfileCreate, db: session.Session = Depends(get_db)):
    profile_create = await create_profile_service(profile_data, db)

    if profile_create is None:
        raise HTTPException(status_code=409, detail="Email already exists")
    return profile_create


# update profile.
@router.patch("/{profile_id}", status_code=200)
async def update_profile(profile_id: int, profile_update: ProfileUpdate, db: session.Session = Depends(get_db)):
    update_profile_service_file = await update_profile_service(
        profile_id, profile_update, db
    )

    if update_profile_service_file is None:
        raise HTTPException(status_code=400, detail="Bad Request")

    # print(update_profile_service_file["status_code"])

    return update_profile_service_file

@router.get("/{profile_id}", status_code=200)
async def get_profile(profile_id: None | int , db: session.Session = Depends(get_db)):
    print(profile_id)
    get_profile_services_file = await get_profile_service(db, profile_id)

    if get_profile_services_file is None:
        raise HTTPException(status_code=404, detail="Bad Request")

    return get_profile_services_file

