# config.py
import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

class Config:
    # App Settings
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", 8000))

    # Database
    DUCKDB_PATH = os.getenv("DUCKDB_PATH", "duckdb/life_metrics.duckdb")

    # Collector API Keys
    WAKATIME_API_KEY = os.getenv("WAKATIME_API_KEY")
    TODOIST_API_TOKEN = os.getenv("TODOIST_API_TOKEN")
    CLOCKIFY_API_KEY = os.getenv("CLOCKIFY_API_KEY")

    @classmethod
    def validate(cls):
        """Optional: Add validation to ensure critical keys exist in production."""
        if cls.ENVIRONMENT == "production":
            missing_keys = []
            if not cls.WAKATIME_API_KEY: missing_keys.append("WAKATIME_API_KEY")
            # Add other mandatory keys here
            
            if missing_keys:
                raise ValueError(f"Missing critical environment variables: {', '.join(missing_keys)}")

config = Config()