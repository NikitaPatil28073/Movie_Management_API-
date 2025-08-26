from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.models.db import SessionLocal
from app.services.movie_service import MovieService
from app.schemas.movie_schema import MovieCreate, MovieUpdate, MovieOut, PaginatedMovies
from app.config import settings

router = APIRouter(prefix="/movies", tags=["Movies"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def service_dep(db: Session = Depends(get_db)):
    return MovieService(db)

@router.get("", response_model=PaginatedMovies, summary="List all movies with pagination")
def list_movies(
    page: int = Query(default=settings.default_page, ge=1),
    limit: int = Query(default=settings.default_limit, ge=1, le=settings.max_limit),
    service: MovieService = Depends(service_dep),
):
    total, items = service.list_movies(page=page, limit=limit)
    return {
        "page": page,
        "limit": limit,
        "total": total,
        "items": [
            MovieOut.model_validate({
                "id": str(m.id),
                "title": m.title,
                "director": m.director,
                "releaseYear": m.releaseYear,
                "genre": m.genre,
                "rating": m.rating,
            }) for m in items
        ]
    }

@router.get("/{id}", response_model=MovieOut, summary="Get a movie by ID")
def get_movie(id: int, service: MovieService = Depends(service_dep)):
    m = service.get_movie(id)
    return MovieOut.model_validate({
        "id": str(m.id),
        "title": m.title,
        "director": m.director,
        "releaseYear": m.releaseYear,
        "genre": m.genre,
        "rating": m.rating,
    })

@router.post("", response_model=MovieOut, status_code=201, summary="Create a new movie")
def create_movie(payload: MovieCreate, service: MovieService = Depends(service_dep)):
    m = service.create_movie(payload)
    return MovieOut.model_validate({
        "id": str(m.id),
        "title": m.title,
        "director": m.director,
        "releaseYear": m.releaseYear,
        "genre": m.genre,
        "rating": m.rating,
    })

@router.put("/{id}", response_model=MovieOut, summary="Update an existing movie")
def update_movie(id: int, payload: MovieUpdate, service: MovieService = Depends(service_dep)):
    m = service.update_movie(id, payload)
    return MovieOut.model_validate({
        "id": str(m.id),
        "title": m.title,
        "director": m.director,
        "releaseYear": m.releaseYear,
        "genre": m.genre,
        "rating": m.rating,
    })

@router.delete("/{id}", status_code=204, summary="Delete a movie by ID")
def delete_movie(id: int, service: MovieService = Depends(service_dep)):
    service.delete_movie(id)
    return None
