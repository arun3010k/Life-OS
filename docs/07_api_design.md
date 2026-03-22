
---

--- `docs/07_api_design.md` ---
```md
# 07_api_design.md

## FastAPI endpoints (local Pi server)

All endpoints are hosted on Pi (e.g., `http://raspberrypi.local:8000`).

### Auth
- `POST /auth/login`  
  - Request: `{ "username": "...", "password": "..." }`  
  - Response: `{ "token": "jwt..." }`  
  - Notes: simple JWT or token; keep local.

### Collectors (internal use)
- `POST /collect/activity`  
  - Accepts: raw activity event JSON (source, app, start_ts, end_ts, title, meta)  
  - Writes to `activity_log`.

- `POST /collect/coding`  
  - Accepts: wakatime daily row or webhook payload.

- `POST /collect/time-entry`  
  - Accepts: Clockify entry JSON.

### Query endpoints (dashboard)
- `GET /metrics/today?user_id=...`  
  - Returns: today's metrics `{ focus_minutes, coding_minutes, distracting_minutes, steps, sleep_hours, life_score }`.

- `GET /metrics/trend?user_id=...&days=7`  
  - Returns: array of daily_metrics for last N days.

- `GET /tasks/open?user_id=...`  
  - Returns list of incomplete tasks from Todoist/Linear with delegation flags.

- `GET /insights/today?user_id=...`  
  - Returns generated insights for the user (array of short messages).

### Admin endpoints
- `POST /admin/aggregate`  
  - Manual trigger to run daily aggregation (requires auth).

- `GET /admin/health`  
  - Return Pi health metrics (db size, free RAM, last successful collector timestamp).

### Webhooks
- Todoist webhook endpoint: `POST /webhook/todoist` (verify signature)
- GitHub webhook endpoint: `POST /webhook/github` (commits/PRs)
- Optional WakaTime webhook if used.

### API Usage Notes
- All collectors should be idempotent (use event ID).
- Respect rate limits for upstream APIs (WakaTime/Clockify/Todoist/GitHub/Google).
- Store API keys in `.env` and never in repo.




-------------


# 07_api_design.md

## FastAPI API Design

All endpoints run on the Raspberry Pi server.

Example base URL:


http://raspberrypi.local:8000


The API supports:

- data collectors
- dashboard queries
- creator analytics
- financial tracking
- system health

---

# Authentication

### POST /auth/login

Authenticate user and return access token.

Request


{
"username": "user",
"password": "password"
}


Response


{
"token": "jwt_token_here"
}


Notes:

- JWT based authentication
- stored locally
- single-user system for MVP

---

# Collector Endpoints

These endpoints ingest raw data from external sources.

---

### POST /collect/activity

Accepts raw activity events.

Source:

- ActivityWatch
- manual logs

Request Example


{
"source": "activitywatch",
"app": "VSCode",
"title": "coding project",
"start_ts": "...",
"end_ts": "...",
"category": "productive"
}


Stored in:


activity_log


---

### POST /collect/coding

Accept WakaTime coding summaries.

Request Example


{
"date": "2026-03-20",
"minutes": 150,
"language": "Python",
"project": "LifeOS"
}


Stored in:


coding_activity


---

### POST /collect/time-entry

Accept manual time entries from Clockify.

Stored in:


time_entries


---

### POST /collect/health

Collect daily health signals.

Example


{
"date": "2026-03-20",
"steps": 6000,
"sleep_hours": 7.2,
"resting_hr": 58
}


Stored in:


health


---

# Creator & Social Media Endpoints

These endpoints track **content creation and knowledge sharing progress**.

This directly addresses the **Additional Income Failure problem** by tracking consistency and progress.

---

### POST /collect/content

Record published content.

Platforms supported:

- LinkedIn
- YouTube
- Instagram
- Blog

Request


{
"platform": "linkedin",
"content_type": "post",
"title": "Learning Data Engineering",
"published_ts": "...",
"url": "..."
}


Stored in:


creator_activity


---

### POST /collect/video

Record YouTube video upload.

Example


{
"platform": "youtube",
"title": "How I built LifeOS",
"duration_minutes": 12,
"published_ts": "..."
}


Stored in:


creator_activity


---

### GET /creator/today

Returns today's creator metrics.

Response


{
"content_published": 1,
"videos_published": 0,
"creator_score": 60
}


---

### GET /creator/streak

Returns publishing streak.

Response


{
"current_streak": 5,
"longest_streak": 14
}


---

### GET /creator/trend?days=30

Returns creator output history.

Response


[
{ "date": "...", "posts": 1, "videos": 0 },
{ "date": "...", "posts": 0, "videos": 1 }
]


---

# Course Creation / Teaching Endpoints

Track Udemy course development progress.

---

### POST /courses/update-progress

Request


{
"course_name": "Data Engineering Fundamentals",
"progress_stage": "recording",
"completion_percent": 35
}


Stages:


planning
recording
editing
published


Stored in:


courses


---

### GET /courses/status

Returns all courses.

Example response


[
{
"course_name": "Data Engineering Fundamentals",
"progress_stage": "recording",
"completion_percent": 35
}
]


---

# Financial Tracking Endpoints

Track revenue streams from creator work.

These endpoints support the **Financial Freedom goal**.

---

### POST /finance/income

Record income from any source.

Example


{
"source": "udemy",
"amount": 120.50,
"currency": "USD",
"date": "2026-03-20"
}


Possible sources:


udemy
youtube_ads
consulting
freelance
course_sales


Stored in:


income_events


---

### GET /finance/monthly

Returns monthly income summary.

Response


{
"month": "2026-03",
"total_income": 340,
"sources": {
"udemy": 200,
"youtube_ads": 90,
"consulting": 50
}
}


---

### GET /finance/progress

Returns passive income progress.

Example


{
"monthly_income": 340,
"target_income": 2000,
"progress_percent": 17
}


---

# Dashboard Metrics Endpoints

Used by the local UI dashboard.

---

### GET /metrics/today

Returns today's metrics.

Example response


{
"focus_minutes": 120,
"coding_minutes": 150,
"distracting_minutes": 140,
"steps": 6200,
"sleep_hours": 7,
"content_published": 1,
"life_score": 73
}


---

### GET /metrics/trend?days=7

Returns historical metrics.

Response


[
{ "date": "...", "life_score": 70 },
{ "date": "...", "life_score": 74 }
]


---

# Task Management Endpoints

---

### GET /tasks/open

Returns open tasks.

Source:


Todoist
Linear


Response


[
{
"title": "Finish system architecture doc",
"project": "LifeOS",
"status": "open"
}
]


---

### GET /tasks/delegated

Returns delegated tasks.

Used for team lead workflows.

---

# Insights Endpoints

---

### GET /insights/today

Returns daily insight summary.

Example


[
"Deep work improved by 20% compared to yesterday",
"Distraction increased due to YouTube usage",
"No content published today — creator consistency broken"
]


---

# Admin Endpoints

---

### POST /admin/aggregate

Manually trigger the daily metrics pipeline.

Steps executed:


1 collect new data
2 compute sessions
3 compute daily_metrics
4 compute life_score


---

### GET /admin/health

Return system health.

Example


{
"db_size_mb": 120,
"memory_usage_mb": 90,
"last_collector_run": "2026-03-20 05:30"
}


---

# Webhooks

These endpoints receive push events from external services.

---

### POST /webhook/todoist

Receive Todoist task updates.

Verify signature.

---

### POST /webhook/github

Receive GitHub events.

Examples:


commits
pull_requests
issues


---

# API Design Principles

### Idempotent collectors

Every collector must include an **event ID** to prevent duplicate inserts.

---

### Rate limit protection

External APIs may enforce limits.

Collectors must implement:


retry logic
backoff strategy


---

### Secure secrets

All API keys stored in:


.env


Never commit credentials to repository.

---

# Summary

The LifeOS API layer enables:

- behavioral data collection
- daily productivity analytics
- creator output tracking
- passive income monitoring
- local dashboard access

This architecture allows LifeOS to function as a **personal productivity intelligence system 