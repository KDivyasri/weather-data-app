import logging
from datetime import datetime
from app.db.session import get_connection

logging.basicConfig(level=logging.INFO)

def compute_yearly_stats():
    start_time = datetime.utcnow()
    logging.info("Yearly aggregation started")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO weather_yearly_stats (
            station_id,
            year,
            avg_max_temp_c,
            avg_min_temp_c,
            total_precipitation_cm
        )
        SELECT
            station_id,
            EXTRACT(YEAR FROM observation_date)::INT AS year,
            AVG(max_temp_c),
            AVG(min_temp_c),
            SUM(precipitation_mm) / 10.0
        FROM weather_observations
        GROUP BY station_id, year
        ON CONFLICT (station_id, year)
        DO UPDATE SET
            avg_max_temp_c = EXCLUDED.avg_max_temp_c,
            avg_min_temp_c = EXCLUDED.avg_min_temp_c,
            total_precipitation_cm = EXCLUDED.total_precipitation_cm;
        """
    )

    conn.commit()
    cursor.close()
    conn.close()

    end_time = datetime.utcnow()
    logging.info(f"Yearly aggregation completed in {end_time - start_time}")