from __future__ import annotations
from datetime import date, datetime
from  pathlib import Path
import requests
from ingestion.nse_bhavcopy.config import BRONZE_PATH, REQUEST_TIMEOUT_SECONDS, USER_AGENT

def build_nse_bhavcopy_url(for_date: date) -> str :
    ymd = for_date.strftime("%Y%m%d")
    return f"https://archives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_{ymd}_F_0000.csv.zip"


def bronze_file_path(for_date: date) -> Path :
    ymd =for_date.strftime("%Y%m%d")
    return BRONZE_PATH/ f"nse_cm_bhavcopy_{ymd}.csv.zip"

def download_bhavcopy(for_date: date , overwrite: bool = False) -> Path :
    BRONZE_PATH.mkdir(parents=True, exist_ok=True)
    output_path = bronze_file_path(for_date)

    if output_path.exists() and not overwrite :
        print(f"[skip] already exists : {output_path}")
        return output_path
    
    url = build_nse_bhavcopy_url(for_date)
    headers = {"User-Agent" : USER_AGENT}

    print(f"[download]{url}")
    response =requests.get(url , headers=headers , timeout=REQUEST_TIMEOUT_SECONDS)
    response.raise_for_status()

    output_path.write_bytes(response.content)
    print(f"[Saved] {output_path}")
    return output_path

def parse_cli_date(date_str : str | None) -> date :
    if not date_str:
        return date.today()
    return datetime.strptime(date_str, "%Y-%m-%d").date()