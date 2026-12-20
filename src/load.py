import duckdb
import pandas as pd
import logging
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "pipeline.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)


def load(day):
    file = ROOT / "gold" / f"{day}.parquet"

    if not file.exists():
        raise FileNotFoundError("Gold faylı tapılmadı!")

    df = pd.read_parquet(file)

    conn = duckdb.connect(str(ROOT / "database.duckdb"))

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS gold_sensor (
                sensor VARCHAR,
                day DATE,
                avg_temp DOUBLE,
                max_pm25 DOUBLE,
                hours_over_35 INTEGER,
                PRIMARY KEY (sensor, day)
            )
        """)

        conn.register("gold_df", df)

        conn.execute("""
            INSERT INTO gold_sensor
            SELECT sensor, day, avg_temp,
                   max_pm25, hours_over_35
            FROM gold_df
            ON CONFLICT (sensor, day) DO UPDATE SET
                avg_temp = EXCLUDED.avg_temp,
                max_pm25 = EXCLUDED.max_pm25,
                hours_over_35 = EXCLUDED.hours_over_35
        """)

        result = conn.execute("""
            SELECT * FROM gold_sensor
            ORDER BY day, sensor
        """).df()

        count = conn.execute("""
            SELECT COUNT(*) FROM gold_sensor
        """).fetchone()[0]

        logging.info("Load uğurludur. COUNT=%s", count)

        print(result)
        print(f"Cədvəldə sətir sayı: {count}")
        print("LOAD UĞURLA BİTDİ!")

    finally:
        conn.close()


if __name__ == "__main__":
    load("2026-11-03")