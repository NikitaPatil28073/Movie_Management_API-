***Movie API***

A simple REST API built with **FastAPI** that allows you to manage movies — add, update, delete, and retrieve movie records.  
This project also includes **unit tests** with `pytest`.

---

## Tech Stack

- **Backend Framework**: [FastAPI](https://fastapi.tiangolo.com/)  
- **Server**: [Uvicorn](https://www.uvicorn.org/)  
- **Database ORM**: [SQLAlchemy](https://www.sqlalchemy.org/)  
- **Data Validation**: [Pydantic](https://docs.pydantic.dev/)  
- **Environment Config**: [python-dotenv](https://pypi.org/project/python-dotenv/)  
- **Testing**: [Pytest](https://docs.pytest.org/) + [Httpx](https://www.python-httpx.org/)  

---

## Create virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

---

## Install dependencies
pip install -r requirements.txt

---

## Run the application
uvicorn app.main:app --reload

---

## Running Tests
pytest

---

## API Docs
FastAPI provides Swagger UI docs at http://127.0.0.1:8000/docs

---
