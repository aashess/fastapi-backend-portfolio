from fastapi import APIRouter, Depends, HTTPException
from pydantic import ValidationError
from sqlalchemy.orm import session

from potfolio.db.database import get_db
# from potfolio.routers.profile_router import create_profile
from potfolio.routers.profile_router import router as profile_router
from potfolio.schema.schema import PortfolioResponse
from potfolio.services.profile_service import get_profile_service

admin_router = APIRouter()

@admin_router.get("/", status_code=200, response_model=PortfolioResponse)
async def get_admin(db: session.Session = Depends(get_db)):
    get_profile = await get_profile_service(db)

    try:
        validated_response = PortfolioResponse.model_validate({"Profile": get_profile})

    except ValidationError as e:
        raise HTTPException(status_code=500, detail='Database response failed')

    return validated_response

admin_router.include_router(profile_router)



