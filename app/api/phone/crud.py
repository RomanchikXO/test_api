"""Здесь работа с Redis-ом"""
import json


def get_address(r, phone: str):
    data = r.get(phone)
    if not data:
        return None
    return json.loads(data)


def create_address(r, record):
    """Создать запись"""
    if r.exists(record.phone):
        return False
    r.set(record.phone, json.dumps({"address": record.address}))
    return True


def update_address(r, phone: str, record):
    """Обновить запись"""
    if not r.exists(phone):
        return False
    r.set(phone, json.dumps({"address": record.address}))
    return True


def delete_address(r, phone: str):
    """Удалить запись"""
    if not r.exists(phone):
        return False
    r.delete(phone)
    return True
