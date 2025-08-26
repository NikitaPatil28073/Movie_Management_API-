from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.movie_model import Movie
from typing import Sequence, Optional

class MovieDAO:
    def __init__(self, db: Session):
        self.db = db

    def create(self, movie: Movie) -> Movie:
        self.db.add(movie)
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def get(self, movie_id: int) -> Optional[Movie]:
        return self.db.get(Movie, movie_id)

    def list(self, offset: int, limit: int) -> tuple[int, Sequence[Movie]]:
        total = self.db.query(Movie).count()
        items = self.db.execute(select(Movie).offset(offset).limit(limit)).scalars().all()
        return total, items

    def update(self, movie: Movie) -> Movie:
        self.db.add(movie)
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def delete(self, movie: Movie) -> None:
        self.db.delete(movie)
        self.db.commit()
