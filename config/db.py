import os
import duckdb
from contextlib import contextmanager
from pathlib import Path

# 1. Robust Path Resolution
# This ensures the DB is always found in the 'database/' folder, 
# regardless of whether a script is run from the root or inside a subfolder like 'jobs/extract/'
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "life_metrics.duckdb"

# 2. Centralized Context Manager
@contextmanager
def get_db_connection(read_only=False):
    """
    Provides a safe, auto-closing connection to DuckDB.
    Usage:
        with get_db_connection() as con:
            con.execute("SELECT * FROM bronze.todoist_tasks")
    """
    # Ensure the database directory exists before connecting
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    con = None
    try:
        # Connect to DuckDB
        con = duckdb.connect(str(DB_PATH), read_only=read_only)
        
        # --- RASPBERRY PI ZERO 2 W HARDWARE GUARDRAILS ---
        # Force DuckDB to respect your 200MB usable RAM limit so it never crashes the Pi
        con.execute("PRAGMA memory_limit='200MB'")
        
        # Limit threads to prevent CPU throttling on the Pi's ARM Cortex-A53
        con.execute("PRAGMA threads=2") 
        
        yield con
        
    finally:
        # This block ALWAYS runs, even if your python script crashes halfway through.
        # It guarantees the DuckDB write-lock is immediately released for the next cron job.
        if con:
            con.close() 