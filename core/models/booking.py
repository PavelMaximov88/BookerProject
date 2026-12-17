"""Pydantic-модели для ответа CreateBooking."""
from datetime import date
from typing import Optional

from pydantic import BaseModel


class BookingDates(BaseModel):
    checkin: date          # "2025-02-01" → date(2025, 2, 1)
    checkout: date


class Booking(BaseModel):
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates              # вложенная модель
    additionalneeds: Optional[str] = None   # необязательное (Pydantic v2!)


class BookingResponse(BaseModel):
    bookingid: int
    booking: Booking                        # вложенная модель