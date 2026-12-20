import json
import logging
from pathlib import Path

import pandas as pd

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


def transform(day):
    bronze = ROOT / "bronze" / day
    silver = ROOT / "silver"
    gold = ROOT / "gold"

    silver.mkdir(exist_ok=True)
    gold.mkdir(exist_ok=True)

    rows = []

    for file in bronze.glob("page_*.json"):
        with open(file, encoding="utf-8") as f:
            data = json.load(f)
            rows.extend(data["items"])

    if not rows:
        raise ValueError("Bronze məlumatları tapılmadı!")

    df = pd.DataFrame(rows)

    df["ts"] = pd.to_datetime(df["ts"])
    df["temp_c"] = pd.to_numeric(df["temp_c"])
    df["pm25"] = pd.to_numeric(df["pm25"])
    df["day"] = df["ts"].dt.date

    df = df.drop_duplicates(subset=["sensor", "ts"])

    df.to_parquet(
        silver / f"{day}.parquet",
        index=False
    )

    result = df.groupby(
        ["sensor", "day"], as_index=False
    ).agg(
        avg_temp=("temp_c", "mean"),
        max_pm25=("pm25", "max"),
        hours_over_35=("pm25", lambda x: (x > 35).sum())
    )

    result["avg_temp"] = result["avg_temp"].round(2)

    result.to_parquet(
        gold / f"{day}.parquet",
        index=False
    )

    logging.info("Silver: %s sətir", len(df))
    logging.info("Gold: %s sətir", len(result))

    print(result)
    print("TRANSFORM UĞURLA BİTDİ!")


if __name__ == "__main__":
    transform("2026-11-03")