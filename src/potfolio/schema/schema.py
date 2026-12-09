

from pydantic import BaseModel, ConfigDict, EmailStr
from pydantic.v1 import EmailStr


class ProfileCreate(BaseModel):
    name: str
    title: str | None = None
    bio: str | None = None
    contact: str | None = None
    email: str
    location: str
    profile_image: str
    resume_url: str | None = None
    github_url: str | None = None
    linkedin_url: str | None = None

    model_config = ConfigDict(from_attributes=True)

class ProfileUpdate(BaseModel):
    name: str | None
    title: str | None = None
    bio: str | None = None
    contact: str | None = None
    email: str | None = None
    location: str | None = None
    profile_image: str | None = None
    resume_url: str | None = None
    github_link: str | None = None
    linkedin: str | None = None

    model_config = ConfigDict(from_attributes=True)

class ProfileResponse(BaseModel):
    id: int
    name: str
    title: str | None = None
    bio: str | None = None
    contact: str | None = None
    email: str
    location: str
    profile_image: str
    resume_url: str | None = None
    github_link: str | None = None
    linkedin: str | None = None

    model_config = ConfigDict(from_attributes=True)



class PortfolioResponse(BaseModel):
    Profile: ProfileResponse

    model_config = ConfigDict(from_attributes=True)

class LoginRequest(BaseModel):
    email: EmailStr
    password: str