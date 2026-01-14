from fastapi import APIRouter, Query
from typing import List, Optional
from datetime import date
from app.db.session import get_connection
from app.api.schemas import (
    WeatherObservationResponse,
    WeatherStatsResponse,
)

router = APIRouter()
@router.get("/")
def root():
    return {
        "project": "Weather Data API",
        "description": "REST API for accessing daily weather observations and yearly aggregated statistics",
        "endpoints": {
            "daily_weather": "/api/weather",
            "yearly_statistics": "/api/weather/stats",
            "documentation": "/docs"
        }
    }
    
@router.get(
    "/weather",
    response_model=List[WeatherObservationResponse],
)
def get_weather(
    station_id: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT station_id, observation_date, max_temp_c, min_temp_c, precipitation_mm
        FROM weather_observations
        WHERE 1=1
    """
    params = []

    if station_id:
        query += " AND station_id = %s"
        params.append(station_id)

    if start_date:
        query += " AND observation_date >= %s"
        params.append(start_date)

    if end_date:
        query += " AND observation_date <= %s"
        params.append(end_date)

    query += " ORDER BY observation_date LIMIT %s OFFSET %s"
    params.extend([limit, offset])

    cursor.execute(query, params)
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [
        WeatherObservationResponse(
            station_id=r[0],
            observation_date=r[1],
            max_temp_c=r[2],
            min_temp_c=r[3],
            precipitation_mm=r[4],
        )
        for r in rows
    ]


@router.get(
    "/weather/stats",
    response_model=List[WeatherStatsResponse],
)
def get_weather_stats(
    station_id: Optional[str] = None,
    year: Optional[int] = None,
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT station_id, year, avg_max_temp_c, avg_min_temp_c, total_precipitation_cm
        FROM weather_yearly_stats
        WHERE 1=1
    """
    params = []

    if station_id:
        query += " AND station_id = %s"
        params.append(station_id)

    if year:
        query += " AND year = %s"
        params.append(year)

    query += " ORDER BY year LIMIT %s OFFSET %s"
    params.extend([limit, offset])

    cursor.execute(query, params)
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [
        WeatherStatsResponse(
            station_id=r[0],
            year=r[1],
            avg_max_temp_c=r[2],
            avg_min_temp_c=r[3],
            total_precipitation_cm=r[4],
        )
        for r in rows
    ]