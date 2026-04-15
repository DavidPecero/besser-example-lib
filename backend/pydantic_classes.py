from datetime import datetime, date, time
from typing import Any, List, Optional, Union, Set
from enum import Enum
from pydantic import BaseModel, field_validator


############################################
# Enumerations are defined here
############################################

class Genre(Enum):
    Technology = "Technology"
    Horror = "Horror"
    Adventure = "Adventure"
    Philosophy = "Philosophy"
    Thriller = "Thriller"
    Cookbooks = "Cookbooks"
    Poetry = "Poetry"
    Fantasy = "Fantasy"
    History = "History"
    Romance = "Romance"

############################################
# Classes are defined here
############################################
class AuthorCreate(BaseModel):
    birth: date
    name: str
    books: Optional[List[int]] = None  # N:M Relationship (optional)


class LibraryCreate(BaseModel):
    address: str
    telephone: str
    web_page: str
    name: str
    books: Optional[List[int]] = None  # N:M Relationship (optional)


class BookCreate(BaseModel):
    stock: int
    price: float
    pages: int
    genre: Genre
    release: date
    title: str
    library: List[int]  # N:M Relationship
    authors: List[int]  # N:M Relationship

    @field_validator('pages')
    @classmethod
    def validate_pages_1(cls, v):
        """OCL Constraint: constraint_Book_0_1"""
        if not (v > 10):
            raise ValueError('pages must be > 10')
        return v

