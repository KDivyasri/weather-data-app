from app.services.ingestion import ingest_weather_data

if __name__ == "__main__":
    ingest_weather_data("data/wx_data")