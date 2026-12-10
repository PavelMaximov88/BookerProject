"""Пути эндпоинтов API. Без хардкода в клиенте."""
from enum import Enum

class Endpoints(Enum):
    PING_ENDPOINT = "ping"
    AUTH_ENDPOINT = "auth"
    BOOKING_ENDPOINT = "booking"

