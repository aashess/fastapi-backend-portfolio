from fastapi import APIRouter, Depends, HTTPException
from pydantic import ValidationError

from ..services.profile_service import get_profile_service
from sqlalchemy.orm import session
from ..db.database import get_db
from potfolio.schema.schema import PortfolioResponse

portfolio_router = APIRouter()

@portfolio_router.get("/", status_code=200, response_model=PortfolioResponse)
async def get_portfolio(db: session.Session = Depends(get_db)):
    profile_data = await get_profile_service(db)

    try:
        validated_response = PortfolioResponse.model_validate({"Profile": profile_data})

    except ValidationError as e:
        print(e)
        raise HTTPException(status_code=500, detail="Database response failed schema validation") from e

    return validated_response


