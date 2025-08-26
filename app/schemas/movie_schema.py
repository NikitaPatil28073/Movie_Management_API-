from pydantic import BaseModel, Field, field_validator
from typing import Optional


class MovieBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    director: Optional[str] = Field(default=None, max_length=255)
    releaseYear: Optional[int] = Field(default=None, ge=1878, le=2100)
    genre: Optional[str] = Field(default=None, max_length=100)
    rating: Optional[int] = Field(default=None, ge=1, le=10)

    @field_validator("title")
    @classmethod
    def title_not_blank(cls, v: str):
        if not v.strip():
            raise ValueError("title cannot be blank")
        return v


class MovieCreate(MovieBase):
    pass


class MovieUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=255)
    director: Optional[str] = Field(default=None, max_length=255)
    releaseYear: Optional[int] = Field(default=None, ge=1878, le=2100)
    genre: Optional[str] = Field(default=None, max_length=100)
    rating: Optional[int] = Field(default=None, ge=1, le=10)


class MovieOut(MovieBase):
    id: str


class PaginatedMovies(BaseModel):
    page: int
    limit: int
    total: int
    items: list[MovieOut]
