# 11_deployment_guide.md

## Deployment Guide — Raspberry Pi Zero 2 W (edge-first)

### Prerequisites
- Raspberry Pi Zero 2 W (512 MB), Raspberry Pi OS Lite recommended
- SD Card (16GB+ recommended)
- Local network with SSH access
- Power supply, optional case

### Recommended OS & base setup
1. Flash Raspberry Pi OS Lite (bullseye or later) to SD card (use Raspberry Pi Imager).
2. Enable SSH (create `ssh` file in boot) and configure Wi-Fi if needed.
3. Boot Pi and `ssh pi@<ip-address>`.

### System preparation
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3 python3-pip git duckdb libpq-dev
# Install system tools
sudo apt install -y nginx # optional, if reverse-proxying


Create service user & repo
sudo adduser lifeos
sudo usermod -aG sudo lifeos
sudo -u lifeos -i
cd ~
git clone <your-repo-url>
Python environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# Requirements (example): fastapi uvicorn duckdb requests pydantic python-dotenv
Configure .env (example)
DATABASE_PATH=/home/lifeos/life_metrics.duckdb
WAKATIME_API_KEY=...
CLOCKIFY_API_KEY=...
TODOIST_TOKEN=...
GITHUB_TOKEN=...
TELEGRAM_BOT_TOKEN=...
TELEGRAM_CHAT_ID=...
SECRET_KEY=...

Keep .env out of Git (.gitignore).

Initialize database

Run migration or create schema script:

python scripts/init_db.py   # creates DuckDB and tables
Systemd service (FastAPI)

Create /etc/systemd/system/lifeos.service:

[Unit]
Description=LifeOS FastAPI
After=network.target

[Service]
User=lifeos
WorkingDirectory=/home/lifeos/lifeos
EnvironmentFile=/home/lifeos/lifeos/.env
ExecStart=/home/lifeos/lifeos/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 1
Restart=always

[Install]
WantedBy=multi-user.target

Enable and start:

sudo systemctl daemon-reload
sudo systemctl enable lifeos
sudo systemctl start lifeos
sudo journalctl -u lifeos -f
Cron jobs (collectors & daily aggregate)

Edit crontab (crontab -e for lifeos user) and add:

# every 30 minutes collector sync
*/30 * * * * /home/lifeos/lifeos/venv/bin/python /home/lifeos/lifeos/collectors/run_all_collectors.py >> /home/lifeos/lifeos/logs/collectors.log 2>&1

# daily aggregation at 06:00
0 6 * * * /home/lifeos/lifeos/venv/bin/python /home/lifeos/lifeos/jobs/daily_aggregate.py >> /home/lifeos/lifeos/logs/aggregate.log 2>&1
Backups

Periodic DB dump to external USB or secure cloud (optional).
Example script:

duckdb /home/lifeos/life_metrics.duckdb "EXPORT DATABASE '/home/lifeos/backup/duckdb_export' (FORMAT PARQUET);"
Monitoring & Logging

Keep logs under /home/lifeos/lifeos/logs/

Systemd provides journalctl -u lifeos

Health endpoint: /admin/health returns db size, free memory, last successful sync.

Security & Access

Use local network only by default.

If exposing externally, use a reverse proxy with TLS (NGINX) and restrict IPs.

Rotate API keys periodically.

Dev / Update workflow

Commit code to GitHub repo.

On Pi: git pull and restart service: sudo systemctl restart lifeos.

For DB schema changes, run migration scripts (documented in scripts/).

Troubleshooting

Collector errors: check collectors.log and verify API keys & network.

Memory issues: reduce collector concurrency, reduce worker counts in uvicorn.

Aggregation slow: profile queries in DuckDB, create derived summary tables.

Uninstall

Stop service: sudo systemctl stop lifeos; sudo systemctl disable lifeos

Remove user & files (optional).

Quick Checklist (post-deploy)

 .env configured

 DB initialized

 Collectors tested

 Daily aggregation runs

 Dashboard loads on local network

 Telegram/email notifications tested


---

If you want, I can now:
- produce these as actual files in your repo (ready-to-commit) and also
- generate the Linear import CSV for Epics & Tasks from the roadmap

Tell me which action you want next (I can create the Linear import CSV and the first Python collector template next).



-----------------------------------------------


# 10_testing_strategy.md

## Testing Strategy

The testing strategy ensures that LifeOS remains:

- accurate
- reliable
- performant on Raspberry Pi
- secure
- maintainable

The system contains multiple subsystems that must be validated:

- data collectors
- metrics pipeline
- Life Score algorithm
- creator analytics
- financial tracking
- dashboard API
- system performance

---

# Testing Goals

1. Ensure correctness of metric calculations (Life Score and Creator Score)
2. Ensure reliability of collectors (idempotency and error handling)
3. Ensure Raspberry Pi memory usage stays within limits
4. Ensure analytics pipeline completes in expected time
5. Validate API responses used by the dashboard
6. Validate creator analytics and financial tracking
7. Ensure security of authentication and credentials

---

# Test Types

## 1. Unit Tests

Unit tests validate small isolated components.

### Metrics Calculation Tests

Validate the correctness of:


focus_score
coding_score
sleep_score
health_score
discipline_score
creator_score
life_score


Test scenarios:

- boundary values
- typical values
- missing values
- extreme values

Example


deep_work_minutes = 180
expected focus_score = 100


Example


steps = 4000
expected health_score = 50


---

### Utility Function Tests

Test helper utilities.

Examples:


timestamp parsing
category classification
session merging logic


Example utilities tested:


parse_time_range()
categorize_activity()
merge_activity_sessions()


---

## 2. Integration Tests

Integration tests verify interactions between components.

---

### Collector → Database Tests

Simulate collector payloads and verify database writes.

Example flow


collector payload
↓
POST /collect/activity
↓
activity_log insert


Assertions

- correct row inserted
- correct duration calculation
- idempotency respected

---

### ETL Pipeline Tests

Validate transformation pipeline.

Example flow


insert sample activity events
↓
run aggregation job
↓
verify daily_metrics
↓
verify daily_score


Assertions


productive_minutes correct
coding_minutes correct
life_score correct


---

### Creator Analytics Tests

Test creator tracking pipeline.

Simulated data


linkedin_post
youtube_video
instagram_post


Expected results


content_published = correct
publishing_streak updated
creator_score calculated correctly


---

### Financial Tracking Tests

Test passive income tracking.

Simulated data


POST /finance/income
{
"source": "udemy",
"amount": 120
}


Assertions


monthly_income updated
finance summary correct
progress_percent correct


---

### API Endpoint Tests

Validate API responses.

Endpoints tested:


GET /metrics/today
GET /metrics/trend
GET /insights/today
GET /creator/streak
GET /finance/monthly
GET /tasks/open


Assertions


correct schema
valid values
no missing fields


---

# 3. End-to-End (E2E) Tests

E2E tests simulate a full daily workflow.

Example scenario:


1 activity events inserted
2 coding activity inserted
3 health signals inserted
4 tasks completed
5 creator content published
6 run daily aggregation
7 request dashboard data


Expected result


daily_metrics correct
creator_score correct
life_score correct
dashboard payload valid


---

# 4. Performance & Resource Tests

These tests ensure LifeOS runs smoothly on a Raspberry Pi.

---

## Memory Profiling

Goal:


< 200 MB memory usage


Test procedure:

- run collectors
- run daily aggregation
- monitor resident memory

Tools:


psutil
memory_profiler


---

## Aggregation Runtime

Daily pipeline must complete quickly.

Target runtime:


< 2–3 minutes


Test dataset:

- simulate 30 days of activity data

Measure:


aggregation job duration


---

## Dashboard Response Time

Dashboard endpoints should be fast.

Target:


< 200 ms response time


Strategy

- cache daily metrics
- avoid heavy queries

---

## Collector Rate Limit Handling

Collectors must respect API limits.

Tests include:


retry logic
exponential backoff
error handling


Simulated scenarios


HTTP 429
API timeouts
network failures


---

# 5. Security Tests

Ensure system security and data protection.

---

### Authentication Tests

Verify endpoints require valid authentication.

Example


GET /admin/aggregate


Expected behavior


401 Unauthorized without token
200 OK with token


---

### Secret Management

Verify secrets are not exposed.

Checks


.env not committed
API keys not logged
credentials masked


---

### Basic Rate Limiting

Prevent abuse of endpoints.

Test cases


multiple rapid requests
API throttling


---

# 6. Test Data Strategy

Testing uses **synthetic datasets** representing realistic user behavior.

Example datasets

### High Focus Day


deep_work_minutes = 200
coding_minutes = 180
steps = 9000
sleep = 7.5
content_published = 1


Expected result


life_score > 85
creator_score > 60


---

### High Distraction Day


deep_work_minutes = 20
coding_minutes = 10
youtube_minutes = 300
sleep = 5


Expected result


life_score < 40


---

### Creator Productivity Day


linkedin_post = 1
youtube_video = 1
course_progress updated


Expected result


creator_score >= 80
publishing_streak increases


---

# 7. Test Automation & CI

Continuous Integration uses **GitHub Actions**.

Pipeline steps


1 install dependencies
2 run lint checks
3 run unit tests
4 run integration tests


Tools used


pytest
black
flake8
isort


Test database


temporary DuckDB file


Pi-specific tests


run locally on Raspberry Pi
or container with limited memory


---

# 8. Acceptance Criteria (v1)

The system is considered stable when:

### Metric Accuracy


Life Score calculations match expected values
Creator Score calculations correct


---

### Collector Reliability


Collectors complete without failure
Duplicate events prevented


---

### System Performance


Daily transform < 3 minutes
Dashboard response < 200ms
Memory usage < 200MB


---

### API Reliability


All endpoints return valid JSON
No crashes or unhandled errors


---

### Dashboard Integrity

Dashboard must correctly display:


Life Score
Focus metrics
Coding metrics
Creator metrics
Financial progress


---

# Summary

The LifeOS testing strategy ensures reliability across:

- productivity analytics
- Life Score algorithm
- creator consistency tracking
- financial freedom metrics
- API stability
- Raspberry Pi performance

This structured testing approach ensures LifeOS remains a **robust personal intelligence platform capable of tracking productivity, learning, health, and creator growth over time.**



------------------------------------------------------------


# 11_deployment_guide.md

# Deployment Guide — LifeOS (Raspberry Pi Zero 2 W)

## Overview

LifeOS is designed as an **edge-first personal intelligence system** that runs on a **Raspberry Pi Zero 2 W**.

The deployment architecture supports:

- productivity analytics
- Life Score computation
- creator consistency tracking
- passive income monitoring
- local dashboard access

All data remains **local-first by default**.

---

# Hardware Requirements

Recommended hardware:

- Raspberry Pi Zero 2 W (512MB RAM)
- 16GB+ SD Card
- Stable power supply
- Wi-Fi or Ethernet connection

Optional:

- USB storage for backups
- Raspberry Pi case with cooling

---

# Operating System

Recommended OS:


Raspberry Pi OS Lite


Reason:

- minimal memory footprint
- no GUI required
- better stability for long-running services

---

# Base System Setup

Flash OS using **Raspberry Pi Imager**.

Enable SSH by creating file:


/boot/ssh


Configure Wi-Fi if required.

Boot the Pi and connect via SSH:


ssh pi@<pi-ip-address>


---

# System Preparation

Update system:

```bash
sudo apt update
sudo apt upgrade -y

Install base dependencies:

sudo apt install -y python3 python3-pip git duckdb libpq-dev

Optional reverse proxy:

sudo apt install -y nginx

Useful monitoring tools:

sudo apt install -y htop
Create Service User

Create dedicated system user.

sudo adduser lifeos
sudo usermod -aG sudo lifeos

Switch to user:

sudo -u lifeos -i

Clone repository:

git clone <your-repo-url>
cd lifeos
Python Environment

Create Python virtual environment.

python3 -m venv venv
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Typical requirements:

fastapi
uvicorn
duckdb
requests
pydantic
python-dotenv
psutil
Configure Environment Variables

Create .env file.

Example:

DATABASE_PATH=/home/lifeos/life_metrics.duckdb

# Productivity APIs
WAKATIME_API_KEY=...
CLOCKIFY_API_KEY=...
TODOIST_TOKEN=...
GITHUB_TOKEN=...

# Health
GOOGLE_FIT_KEY=...

# Creator APIs
YOUTUBE_API_KEY=...
LINKEDIN_ACCESS_TOKEN=...

# Notifications
TELEGRAM_BOT_TOKEN=...
TELEGRAM_CHAT_ID=...

# Security
SECRET_KEY=...

# Financial tracking
FINANCE_DEFAULT_CURRENCY=USD

Important:

.env must never be committed to Git

Add to .gitignore.

Initialize Database

Run initialization script.

python scripts/init_db.py

This creates:

life_metrics.duckdb

Tables created:

activity_log
coding_activity
tasks
health
creator_activity
courses
income_events
daily_metrics
daily_score
FastAPI Systemd Service

Create system service.

File:

/etc/systemd/system/lifeos.service

Service definition:

[Unit]
Description=LifeOS FastAPI Service
After=network.target

[Service]
User=lifeos
WorkingDirectory=/home/lifeos/lifeos
EnvironmentFile=/home/lifeos/lifeos/.env
ExecStart=/home/lifeos/lifeos/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 1
Restart=always

[Install]
WantedBy=multi-user.target

Enable service:

sudo systemctl daemon-reload
sudo systemctl enable lifeos
sudo systemctl start lifeos

Check logs:

sudo journalctl -u lifeos -f
Cron Jobs

LifeOS uses cron for collectors and analytics pipeline.

Edit crontab:

crontab -e

Add jobs.

Collector Sync

Runs every 30 minutes.

*/30 * * * * /home/lifeos/lifeos/venv/bin/python /home/lifeos/lifeos/collectors/run_all_collectors.py >> /home/lifeos/lifeos/logs/collectors.log 2>&1

Collectors executed:

activitywatch
wakatime
clockify
todoist
github
youtube
creator_content
Daily Aggregation

Runs every morning.

0 6 * * * /home/lifeos/lifeos/venv/bin/python /home/lifeos/lifeos/jobs/daily_aggregate.py >> /home/lifeos/lifeos/logs/aggregate.log 2>&1

Pipeline executed:

activity_log
↓
sessions
↓
daily_metrics
↓
daily_score
↓
insight_generation
Creator Analytics Jobs

Optional scheduled jobs for creator tracking.

Example:

0 */6 * * * python collectors/youtube_collector.py

Tracks:

video uploads
views
engagement metrics
Financial Tracking

Income tracking does not require external APIs initially.

Income events recorded via:

POST /finance/income

Example sources:

udemy
youtube_ads
consulting
freelance
course_sales

Stored in:

income_events
Backup Strategy

Database backups should run periodically.

Example export:

duckdb /home/lifeos/life_metrics.duckdb \
"EXPORT DATABASE '/home/lifeos/backup/duckdb_export' (FORMAT PARQUET);"

Recommended frequency:

weekly

Optional:

upload backup to Google Drive

copy to USB storage

Monitoring & Logging

Logs directory:

/home/lifeos/lifeos/logs/

Log files include:

collectors.log
aggregate.log
api.log

System monitoring tools:

htop
journalctl

Health endpoint:

GET /admin/health

Example response:

{
 "db_size_mb": 120,
 "free_memory_mb": 240,
 "last_collector_sync": "2026-03-20 05:30"
}
Security & Network Access

Default mode:

local network only

Access dashboard:

http://raspberrypi.local:8000

Optional external access:

configure NGINX reverse proxy

enable TLS

restrict IP addresses

Update Workflow

Update system from GitHub.

git pull

Restart service:

sudo systemctl restart lifeos

If database schema changes:

python scripts/migrate_db.py
Troubleshooting
Collector Errors

Check logs:

logs/collectors.log

Verify:

API keys

network connectivity

rate limits

Memory Issues

If memory pressure occurs:

reduce uvicorn workers
reduce collector frequency

Target memory usage:

< 200 MB
Slow Aggregation

Check DuckDB queries.

Possible solutions:

add summary tables
optimize aggregation queries
limit raw event retention
Uninstall Procedure

Stop service:

sudo systemctl stop lifeos
sudo systemctl disable lifeos

Remove files:

rm -rf /home/lifeos/lifeos

Remove user:

sudo deluser lifeos
Post Deployment Checklist

Verify the following:

.env configured
database initialized
collectors running
daily aggregation running
dashboard accessible
telegram notifications working
creator tracking operational
financial tracking enabled
Final Architecture After Deployment
Collectors
↓
DuckDB Database
↓
Daily Metrics Pipeline
↓
Life Score Algorithm
↓
Insights Engine
↓
FastAPI Dashboard
↓
Local Web UI

LifeOS now operates as a fully self-hosted personal intelligence system capable of tracking:

productivity

coding practice

health

creator consistency

financial progress