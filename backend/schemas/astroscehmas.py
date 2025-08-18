from pydantic import BaseModel, Field
from datetime import date, time

class BirthDetails(BaseModel):
    name: str = Field(..., example="Arun")
    date_of_birth: date = Field(..., example="201-05-15")
    time_of_birth: time = Field(..., example="14:30:00")
    place_of_birth: str = Field(..., example="Gurgaon")

class HoroscopeResponse(BaseModel):
    name: str
    zodiac: str
    traits: str
    lucky_color: str
    lucky_number: int
    time_influence: str
    place: str

class AskRequest(BirthDetails):
    question: str = Field(..., example="Career outlook for next 6 months?")

class AskResponse(BaseModel):
    answer: str
