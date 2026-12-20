import json
import time
import random
import logging
from pathlib import Path
from datetime import datetime
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

BASE_URL = "http://127.0.0.1:8000/v1/readings"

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

def fetch_page(day, page, per_page=20):
    url = f"{BASE_URL}?date={day}&page={page}&per_page={per_page}"

    for attempt in range(6):
        try:
            with urlopen(url, timeout=15) as response:
                data = json.load(response)

            logging.info("200 | date=%s page=%s", day, page)
            return data

        except HTTPError as e:
            logging.warning("HTTP %s | page=%s", e.code, page)

            if e.code not in (429, 503):
                raise

            retry_after = e.headers.get("Retry-After")
            delay = min(2 ** attempt, 30) + random.uniform(0, 1)

            if retry_after and retry_after.isdigit():
                delay = max(delay, int(retry_after))

        except (URLError, TimeoutError) as e:
            logging.warning("Connection error: %s", e)
            delay = min(2 ** attempt, 30) + random.uniform(0, 1)

        if attempt == 5:
            raise RuntimeError("Təkrar cəhdlər bitdi.")

        logging.info("Retry | %.2f saniyə", delay)
        time.sleep(delay)

def extract(day):
    datetime.strptime(day, "%Y-%m-%d")
    folder = ROOT / "bronze" / day
    folder.mkdir(parents=True, exist_ok=True)

    page = 1

    while True:
        data = fetch_page(day, page)
        items = data["items"]

        if not items:
            break

        with open(folder / f"page_{page}.json",
                  "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        yield page

        if len(items) < 20:
            break

        page += 1

if __name__ == "__main__":
    for page in extract("2026-11-03"):
        print(f"Səhifə {page} saxlanıldı.")

    print("EXTRACT UĞURLA BİTDİ!")