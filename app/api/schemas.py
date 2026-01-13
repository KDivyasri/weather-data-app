from datetime import date
from pydantic import BaseModel
from typing import Optional

class WeatherObservationResponse(BaseModel):
    station_id: str
    observation_date: date
    max_temp_c: Optional[float]
    min_temp_c: Optional[float]
    precipitation_mm: Optional[float]

class WeatherStatsResponse(BaseModel):
    station_id: str
    year: int
    avg_max_temp_c: Optional[float]
    avg_min_temp_c: Optional[float]
    total_precipitation_cm: Optional[float]