from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

BRONZE_PATH = PROJECT_ROOT /"lake"/"bronze"/"source=nse_bhavcopy"

SILVER_PATH = PROJECT_ROOT/"lake"/"silver"/"table=nse_equity_eod"

REQUEST_TIMEOUT_SECONDS = 30

USER_AGENT = "openfin-lakehose/0.1 (learning-project)"