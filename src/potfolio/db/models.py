from typing import Optional
from sqlalchemy import String, Integer, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column

from potfolio.db.database import Base


class Skill(Base):
    __tablename__ = 'skills'

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    category: Mapped[Optional[str]] = mapped_column(
        String(100)
    )

    proficiency: Mapped[Optional[str]] = mapped_column(
        String(100)
    )

class Profile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100)
    )
    title: Mapped[str | None] = mapped_column(
        String(100)
    )
    bio: Mapped[str | None] = mapped_column(
        Text
    )
    contact: Mapped[int | None] = mapped_column(
        Integer
    )

    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
        index=True
    )
    location: Mapped[str] = mapped_column(
        String
    )
    profile_image: Mapped[str] = mapped_column(
        String
    )
    resume_url: Mapped[str | None] = mapped_column(
        String
    )
    github_url: Mapped[str | None] = mapped_column(
        String
    )
    linkedin_url: Mapped[str | None] = mapped_column(
        String
    )

class Education(Base):
    __tablename__ = "education"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    university: Mapped[str] = mapped_column(
        String(100)
    )

    degree: Mapped[str] = mapped_column(
        String(100)
    )

    start_date: Mapped[int] = mapped_column(
        Integer
    )
    end_date: Mapped[int] = mapped_column(
        Integer
    )

class Experience(Base):
    __tablename__ = "experience"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String
    )

    position: Mapped[str] = mapped_column(
        String
    )

    start_date: Mapped[int] = mapped_column()

    end_date: Mapped[int] = mapped_column()

    description: Mapped[str] = mapped_column(
        Text
    )

class Projects(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100)
    )

    description: Mapped[str] = mapped_column(
        Text
    )

    github_url: Mapped[str] = mapped_column()

    live_url: Mapped[str | None] = mapped_column()

    thumbnail_url: Mapped[str | None] = mapped_column()


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )
    email: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    hashed_password: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    role: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        default="admin"
    )



