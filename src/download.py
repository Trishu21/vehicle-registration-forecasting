"""Download the raw datasets into data/raw and print their row counts."""
from pathlib import Path
from urllib.request import Request, urlopen

import pandas as pd

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
DATA = "https://storage.data.gov.my"
URLS = [f"{DATA}/transportation/cars_{y}.parquet" for y in range(2018, 2027)]
URLS.append(f"{DATA}/commodities/fuelprice.parquet")
URLS.append("https://storage.dosm.gov.my/population/population_state.parquet")


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    for url in URLS:
        target = RAW / url.rsplit('/', 1)[-1]
        request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(request) as response:
            target.write_bytes(response.read())
        df = pd.read_parquet(target)
        column = "date_reg" if "date_reg" in df.columns else "date"
        print(f"{target.name}: {len(df):,} rows, latest date {df[column].max()}")


if __name__ == "__main__":
    main()
