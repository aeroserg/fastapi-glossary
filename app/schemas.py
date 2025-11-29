from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class TermBase(BaseModel):
    keyword: str = Field(min_length=1, max_length=128)
    description: str


class TermCreate(TermBase):
    pass


class TermUpdate(BaseModel):
    keyword: Optional[str] = Field(default=None, min_length=1, max_length=128)
    description: Optional[str] = None


class Term(TermBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
