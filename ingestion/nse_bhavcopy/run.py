import argparse
from ingestion.nse_bhavcopy.config import BRONZE_PATH , SILVER_PATH
from ingestion.nse_bhavcopy.downloader import download_bhavcopy , parse_cli_date

def main() -> None:
    parser = argparse.ArgumentParser(description="NSE BhavCopy  ingestion runner")
    parser.add_argument("--date" , required=False , help="Date in YYYY-MM-DD format")
    parser.add_argument("--overwrite" , action="store_true", help="Overwrite existing file if present")
    args = parser.parse_args()

    BRONZE_PATH.mkdir(parents=True, exist_ok = True)
    SILVER_PATH.mkdir(parents=True, exist_ok = True)

    run_date = parse_cli_date(args.date)
    saved_file = download_bhavcopy(run_date , overwrite=args.overwrite)

    print("Download step OK")
    print(f"Bronze path: {BRONZE_PATH}")

if __name__ == "__main__":
    main()