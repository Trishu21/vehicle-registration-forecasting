from pathlib import Path
from urllib.request import Request, urlopen
import pandas as pd

# Folder to store the downloaded datasets
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"

# Dataset URLs used in Google Colab
URLS = [
    "https://storage.data.gov.my/transportation/registrations_type_fuel.csv",
    "https://storage.dosm.gov.my/cpi/cpi_2d.csv"
]


def main():
    RAW.mkdir(parents=True, exist_ok=True)

    for url in URLS:
        filename = url.split("/")[-1]
        target = RAW / filename

        request = Request(url, headers={"User-Agent": "Mozilla/5.0"})

        with urlopen(request) as response:
            target.write_bytes(response.read())

        df = pd.read_csv(target)

        print(f"Downloaded: {filename}")
        print(f"Total rows: {len(df):,}")
        print(f"Latest date: {df['date'].max()}")
        print()


if __name__ == "__main__":
    main()
