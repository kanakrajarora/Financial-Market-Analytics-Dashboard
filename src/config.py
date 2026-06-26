from pathlib import Path

# Base Project Directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database
DATABASE_PATH = BASE_DIR / "data" / "market.db"

# Default Configuration
DEFAULT_TICKER = "AAPL"
DEFAULT_START_DATE = "2020-01-01"

# Output Directories
REPORTS_DIR = BASE_DIR / "reports"
ASSETS_DIR = BASE_DIR / "assets"

REPORTS_DIR.mkdir(exist_ok=True)
ASSETS_DIR.mkdir(exist_ok=True)
DATABASE_PATH.parent.mkdir(exist_ok=True)