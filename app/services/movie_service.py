from sqlalchemy.orm import Session
from app.dao.movie_dao import MovieDAO
from app.models.movie_model import Movie
from app.schemas.movie_schema import MovieCreate, MovieUpdate
from app.errors import NotFoundError, ValidationAppError

class MovieService:
    def __init__(self, db: Session):
        self.dao = MovieDAO(db)

    def create_movie(self, data: MovieCreate) -> Movie:
        movie = Movie(**data.model_dump())
        return self.dao.create(movie)

    def get_movie(self, movie_id: int) -> Movie:
        movie = self.dao.get(movie_id)
        if not movie:
            raise NotFoundError("Movie not found")
        return movie

    def list_movies(self, page: int, limit: int) -> tuple[int, list[Movie]]:
        if page < 1:
            raise ValidationAppError("page must be >= 1")
        if limit < 1:
            raise ValidationAppError("limit must be >= 1")
        offset = (page - 1) * limit
        total, items = self.dao.list(offset=offset, limit=limit)
        return total, list(items)

    def update_movie(self, movie_id: int, data: MovieUpdate) -> Movie:
        movie = self.get_movie(movie_id)
        update_data = data.model_dump(exclude_unset=True)
        for k, v in update_data.items():
            setattr(movie, k, v)
        return self.dao.update(movie)

    def delete_movie(self, movie_id: int) -> None:
        movie = self.get_movie(movie_id)
        self.dao.delete(movie)
