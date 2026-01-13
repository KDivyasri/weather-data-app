import os
import logging
from datetime import datetime
from app.db.session import get_connection

logging.basicConfig(level=logging.INFO)

def parse_value(value, divisor=1):
    if value == "-9999":
        return None
    return float(value) / divisor

def ingest_weather_data(data_dir: str):
    start_time = datetime.utcnow()
    logging.info("Weather ingestion started")

    conn = get_connection()
    cursor = conn.cursor()

    records_inserted = 0

    for filename in os.listdir(data_dir):
        station_id = filename.replace(".txt", "")
        file_path = os.path.join(data_dir, filename)

        with open(file_path, "r") as f:
            for line in f:
                date_str, max_t, min_t, precip = line.strip().split("\t")

                cursor.execute(
                    """
                    INSERT INTO weather_observations
                    (station_id, observation_date, max_temp_c, min_temp_c, precipitation_mm)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (station_id, observation_date) DO NOTHING;
                    """,
                    (
                        station_id,
                        datetime.strptime(date_str, "%Y%m%d").date(),
                        parse_value(max_t, 10),
                        parse_value(min_t, 10),
                        parse_value(precip, 10),
                    ),
                )
                records_inserted += cursor.rowcount

    conn.commit()
    cursor.close()
    conn.close()

    end_time = datetime.utcnow()
    logging.info(f"Ingestion completed. Records inserted: {records_inserted}")
    logging.info(f"Duration: {end_time - start_time}")