from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String
from app.models.db import Base

class Movie(Base):
    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    director: Mapped[str | None] = mapped_column(String(255), nullable=True)
    releaseYear: Mapped[int | None] = mapped_column(Integer, nullable=True)
    genre: Mapped[str | None] = mapped_column(String(100), nullable=True)
    rating: Mapped[int | None] = mapped_column(Integer, nullable=True)
