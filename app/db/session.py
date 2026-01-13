import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="weather_db",
        user="postgres",
        password="Dividivi@456",
        host="localhost",
        port=5432
    )