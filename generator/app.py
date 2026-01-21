import os
import random
import time
from datetime import datetime, timezone

import psycopg2

DB_HOST = os.getenv("DB_HOST", "events-db")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "weather")
DB_USER = os.getenv("DB_USER", "weather")
DB_PASSWORD = os.getenv("DB_PASSWORD", "weather")

INSERT_DELAY = float(os.getenv("INSERT_DELAY", "1.0"))
STATION_ID = int(os.getenv("STATION_ID", "101"))

CONDITIONS = ["clear", "cloudy", "rain", "snow", "fog", "storm"]


def connect():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )


def wait_for_db():
    while True:
        try:
            conn = connect()
            conn.close()
            print("DB is available")
            return
        except psycopg2.OperationalError as exc:
            print(f"DB unavailable, retry in 3s: {exc}")
            time.sleep(3)


def realistic_weather():
    condition = random.choices(
        CONDITIONS,
        weights=[35, 30, 15, 5, 10, 5],
        k=1
    )[0]

    if condition == "snow":
        temp = random.uniform(-18, 2)
    elif condition == "storm":
        temp = random.uniform(5, 22)
    else:
        temp = random.uniform(-8, 32)

    if condition in ("rain", "fog"):
        humidity = random.uniform(75, 98)
    elif condition == "snow":
        humidity = random.uniform(60, 92)
    else:
        humidity = random.uniform(30, 78)

    if condition in ("storm", "rain"):
        pressure = random.uniform(985, 1008)
    else:
        pressure = random.uniform(1000, 1036)

    if condition == "storm":
        wind_speed = random.uniform(10, 22)
    elif condition in ("rain", "snow"):
        wind_speed = random.uniform(3, 14)
    else:
        wind_speed = random.uniform(0, 10)

    wind_dir = random.randint(0, 359)

    return (
        round(temp, 2),
        round(humidity, 2),
        round(pressure, 2),
        round(wind_speed, 2),
        wind_dir,
        condition,
    )


def insert_event(conn):
    recorded_at = datetime.now(timezone.utc)
    t, h, p, ws, wd, cond = realistic_weather()

    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO weather_events
              (recorded_at, station_id, temperature_c, humidity_pct,
               pressure_hpa, wind_speed_mps, wind_dir_deg, condition)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
            """,
            (recorded_at, STATION_ID, t, h, p, ws, wd, cond),
        )
    conn.commit()

    print(
        f"[{recorded_at.isoformat()}] "
        f"station={STATION_ID} t={t}C hum={h}% "
        f"p={p}hPa wind={ws}mps dir={wd} cond={cond}"
    )


def main():
    wait_for_db()
    conn = connect()

    while True:
        try:
            insert_event(conn)
            time.sleep(INSERT_DELAY)
        except psycopg2.OperationalError as exc:
            print(f"Lost DB connection, reconnecting in 3s: {exc}")
            time.sleep(3)
            conn = connect()


if __name__ == "__main__":
    main()
