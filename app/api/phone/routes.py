from fastapi import APIRouter, HTTPException
from app.core.redis_client import r
from .models import CreateRecord, UpdateAddress
from .crud import get_address, create_address, update_address, delete_address

router = APIRouter(prefix="/address", tags=["phone"])


@router.get("/{phone}")
def read_address(phone: str):
    data = get_address(r, phone)
    if not data:
        raise HTTPException(status_code=404, detail="Phone not found")
    return data


@router.post("/", status_code=201)
def add_address(record: CreateRecord):
    if not create_address(r, record):
        raise HTTPException(status_code=409, detail="Phone already exists")
    return {"status": "created", "phone": record.phone}


@router.put("/{phone}")
def change_address(phone: str, record: UpdateAddress):
    if not update_address(r, phone, record):
        raise HTTPException(status_code=404, detail="Phone not found")
    return {"status": "updated", "phone": phone, "address": record.address}


@router.delete("/{phone}", status_code=204)
def remove_address(phone: str):
    if not delete_address(r, phone):
        raise HTTPException(status_code=404, detail="Phone not found")
    return