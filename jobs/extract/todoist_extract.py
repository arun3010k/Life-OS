import os
import sys
import requests
import json
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# 1. Setup absolute paths for Enterprise reliability
BASE_DIR = Path(__file__).resolve().parents[2] 
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

# 2. Load Environment
load_dotenv(BASE_DIR / ".env")

# 3. Import Database Manager
from config.db import get_db_connection

# 4. Configuration
TODOIST_TOKEN = os.getenv('TODOIST_API_TOKEN') 
HEADERS = {"Authorization": f"Bearer {TODOIST_TOKEN}"}

def extract_projects():
    print(f"[{datetime.now()}] 📥 Fetching Todoist Projects...")
    response = requests.get("https://api.todoist.com/api/v2/projects", headers=HEADERS)
    response.raise_for_status()
    projects = response.json()
    
    data = []
    for p in projects:
        if isinstance(p, dict):
            data.append((
                str(p.get('id')),
                p.get('name', 'Unknown'),
                str(p.get('parent_id')) if p.get('parent_id') else None,
                p.get('is_archived', False)
            ))
    
    if data:
        with get_db_connection() as con:
            con.executemany("""
                INSERT INTO bronze.todoist_projects (id, name, parent_id, is_archived)
                VALUES (?, ?, ?, ?)
                ON CONFLICT (id) DO UPDATE SET 
                    name = EXCLUDED.name,
                    parent_id = EXCLUDED.parent_id,
                    is_archived = EXCLUDED.is_archived;
            """, data)
        print(f"   ✅ Upserted {len(data)} projects.")

def extract_active_tasks():
    print(f"[{datetime.now()}] 📥 Fetching Active Todoist Tasks...")
    response = requests.get("https://api.todoist.com/api/v2/tasks", headers=HEADERS)
    response.raise_for_status()
    tasks = response.json()
    
    data = []
    for t in tasks:
        if isinstance(t, dict):
            due_info = t.get('due') or {}
            data.append((
                str(t.get('id')),
                t.get('content', 'No Content'),
                str(t.get('project_id')),
                str(t.get('section_id')) if t.get('section_id') else None,
                t.get('priority', 1),
                due_info.get('date'),
                str(t.get('responsible_uid')) if t.get('responsible_uid') else None,
                t.get('added_at') 
            ))
    
    if data:
        with get_db_connection() as con:
            con.executemany("""
                INSERT INTO bronze.todoist_tasks 
                (id, content, project_id, section_id, priority, due_date, responsible_uid, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT (id) DO UPDATE SET 
                    content = EXCLUDED.content,
                    project_id = EXCLUDED.project_id,
                    section_id = EXCLUDED.section_id,
                    priority = EXCLUDED.priority,
                    due_date = EXCLUDED.due_date,
                    responsible_uid = EXCLUDED.responsible_uid;
            """, data)
        print(f"   ✅ Upserted {len(data)} active tasks.")

def extract_completed_tasks():
    print(f"[{datetime.now()}] 📥 Fetching Completed Todoist Tasks...")
    response = requests.get("https://api.todoist.com/api/v1/tasks/completed", headers=HEADERS)
    response.raise_for_status()
    items = response.json()
    
    data = []
    for item in items:
        if isinstance(item, dict):
            data.append((
                str(item.get('id')),
                str(item.get('task_id')), 
                item.get('content'),
                str(item.get('project_id')),
                item.get('completed_at')
            ))
    
    if data:
        with get_db_connection() as con:
            con.executemany("""
                INSERT INTO bronze.todoist_completed_tasks 
                (id, task_id, content, project_id, completed_at)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT (id) DO UPDATE SET 
                    content = EXCLUDED.content,
                    project_id = EXCLUDED.project_id,
                    completed_at = EXCLUDED.completed_at;
            """, data)
        print(f"   ✅ Upserted {len(data)} completed tasks.")

def extract_user_stats():
    print(f"[{datetime.now()}] 📥 Fetching Todoist User Stats...")
    response = requests.get("https://api.todoist.com/api/v1/tasks/completed/stats", headers=HEADERS)
    response.raise_for_status()
    payload = response.json()
    
    daily_stats = {item['date']: {'completed': item['total_completed'], 'karma': 0} for item in payload.get('days_items', [])}
    for item in payload.get('karma_graph_data', []):
        if item['date'] in daily_stats:
            daily_stats[item['date']]['karma'] = item['karma_avg']

    data = [(d, s['karma'], s['completed']) for d, s in daily_stats.items()]
    
    if data:
        with get_db_connection() as con:
            con.executemany("""
                INSERT INTO bronze.todoist_user_stats (date, karma_score, completed_count)
                VALUES (?, ?, ?)
                ON CONFLICT (date) DO UPDATE SET 
                    karma_score = EXCLUDED.karma_score,
                    completed_count = EXCLUDED.completed_count;
            """, data)
        print(f"   ✅ Upserted {len(data)} days of user stats.")

def run_todoist_pipeline():
    if not TODOIST_TOKEN:
        print("❌ Error: TODOIST_API_TOKEN environment variable is missing.")
        return

    print("🚀 Starting Todoist Enterprise Extractor...")
    try:
        extract_projects()
        extract_active_tasks()
        extract_completed_tasks()
        extract_user_stats()
        print("🎉 Todoist Extraction Complete!")
    except Exception as e:
        print(f"❌ Pipeline failed: {e}")

if __name__ == "__main__":
    run_todoist_pipeline()