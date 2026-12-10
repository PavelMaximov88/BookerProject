"""Учётные данные и таймауты. Не в коде клиента."""
from enum import Enum


class Users(Enum):
    USERNAME = "admin"
    PASSWORD = "password123"


class Timeouts(Enum):
    TIMEOUT = 5 # секунд