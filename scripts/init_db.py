import sys
from pathlib import Path

# Add the root LIFE_OS folder to Python's path so we can cleanly import our config.
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from config.db import get_db_connection

DDL_DIR = BASE_DIR / "ddl"

def init_database():
    print("🚀 Initializing LifeOS Enterprise Database Pipeline...")

    if not DDL_DIR.exists():
        print(f"❌ Error: DDL directory not found at {DDL_DIR}")
        return

    # Grab all .sql files and sort them to ensure 01_bronze runs before 02_silver
    sql_files = sorted(DDL_DIR.glob("*.sql"))

    if not sql_files:
        print("⚠️ No SQL files found in the 'ddl' directory.")
        return

    # Connect to DuckDB using our centralized manager (with the 200MB Pi limit)
    with get_db_connection() as con:
        for sql_file in sql_files:
            print(f"📄 Executing: {sql_file.name}...")
            try:
                with open(sql_file, "r") as f:
                    sql_query = f.read()

                # Execute the DDL file to build the schemas and tables
                con.execute(sql_query)
                print(f"   ✅ Successfully built schemas from {sql_file.name}")

            except Exception as e:
                print(f"   ❌ Failed to execute {sql_file.name}")
                print(f"      Error: {e}")
                break

    print("🎉 Database initialization complete!")

if __name__ == "__main__":
    init_database()