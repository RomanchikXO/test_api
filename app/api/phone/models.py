"""Pydantic схемы"""

from pydantic import BaseModel


class CreateRecord(BaseModel):
    phone: str
    address: str


class UpdateAddress(BaseModel):
    address: str