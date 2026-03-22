# 05_system_architecture.md

## System Overview
Lightweight edge-first architecture optimized for Raspberry Pi Zero 2 W. Collector modules fetch/receive events and append to a local DuckDB. Daily transforms produce `daily_metrics` and `daily_score`. A FastAPI app serves the HTMX/Tailwind dashboard and exposes local endpoints for the UI and simple integrations.


## High level flow

Capture Layer (sources)
  - ActivityWatch (desktop)
  - WakaTime (coding)
  - Clockify (manual timers)
  - Todoist (personal tasks)
  - GitHub (commits/PRs)
  - Google Fit (health)
  - YouTube Data (watch time)
  - Loop Habit Tracker (habits export)
      ↓ (HTTP pulls / webhooks / exports)
Edge (Raspberry Pi Zero 2 W)
  - collectors/ (Python)
  - duckdb/ life_metrics.duckdb
  - FastAPI app (api/, endpoints)
  - cron jobs (daily transforms, report)
      ↓
UI / Command Center (local web)
  - HTMX/Tailwind rendered pages
  - Notion (docs + weekly reviews)
  - Google Sheets optional for sharing
Cloud (optional / future)
  - Databricks / Gemini (heavy ML & agentic insights)


  Component Responsibilities

Collectors: small Python scripts that call each source API (or read exports) and insert raw events into activity_log (Bronze).

DuckDB: single-file analytical DB; houses raw events, silver transforms, and gold metrics.

Metrics Engine: daily transformer (Python script) that aggregates events to daily metrics and computes Life Score.

FastAPI: serves the dashboard, simple auth, and endpoints for manual triggers.

Dashboard (HTMX/Tailwind): minimal client-side JS, server renders fragments to reduce memory.

Cron: schedules collectors and daily aggregation (e.g., 06:00 daily).

Design principles

Single responsibility per tool, avoid duplication.

Keep per-event row small and column-sparse.

Use server-side rendering and HTMX to avoid heavy client JS.

Small, testable modules and configuration via .env.

Security

Store API tokens in .env on Pi (no credentials in repo).

HTTPS optional for local (use local network only or reverse proxy with TLS when exposing).

Simple password/JWT for dashboard access.

Scaling Path

Swap DuckDB → Postgres when moving to cloud or multi-user.

Move heavy insights to Databricks / cloud.

Keep same collectors/APIs so migration is straightforward.



---------------------------------------------------



# 05_system_architecture.md

# System Architecture

## System Overview

LifeOS follows a **lightweight edge-first architecture** optimized for the **Raspberry Pi Zero 2 W**.

Collector modules fetch or receive behavioral signals from multiple tools and append them to a **local DuckDB database**.

Daily transformation jobs process the raw event data into structured metrics such as:

- daily productivity metrics
- behavioral trends
- Life Score

A **FastAPI application** serves a lightweight dashboard using **HTMX + Tailwind**, exposing local APIs that power the UI and simple integrations.

The architecture is designed to remain:

- extremely lightweight
- privacy-first
- resilient under low memory conditions

Heavy AI analytics and advanced insights are reserved for **optional future cloud processing**.

---

# High Level Data Flow


Capture Layer (Sources)

Productivity Signals

ActivityWatch (desktop activity)

WakaTime (coding time)

Clockify (manual timers)

Task & Work Signals

Todoist (personal tasks)

GitHub (commits / pull requests)

Health Signals

Google Fit (steps / sleep / workouts)

Media & Learning Signals

YouTube Data API (watch time)

Habit Tracking

Loop Habit Tracker (habit exports)

Creator / Knowledge Sharing Signals

LinkedIn (post activity - manual log or export)

YouTube Creator Data (videos published / views)

Instagram (post frequency - manual input)

Udemy Instructor Data (course creation progress)

↓

(HTTP API pulls / exports / webhooks)

Edge Device (Raspberry Pi Zero 2 W)

collectors/
Python collectors for each integration

duckdb/
life_metrics.duckdb

metrics_engine/
daily aggregation + scoring

FastAPI application
api/
endpoints/
auth/

cron jobs
collectors schedule
daily transforms
insight generation

    ↓

Local Command Center (Dashboard)

UI Stack

HTMX

TailwindCSS

Dashboard Views

Daily Life Score

Focus analytics

Coding activity

Health correlations

Delegation tracking

Creator output metrics

Supporting Tools

Notion (weekly reviews)

Google Sheets (optional sharing)

↓

Optional Cloud Layer (Future)

Advanced Analytics

Databricks

ML models

Agentic insight generation

LLM Processing

Gemini / OpenAI

Long-term storage

Postgres / Lakehouse


---

# Component Responsibilities

## Collectors

Collectors are small Python scripts responsible for ingesting signals from external sources.

Each collector:

- Calls external APIs
- Reads exports
- Inserts events into **Bronze tables**

Example collectors:


collectors/
wakatime_collector.py
activitywatch_collector.py
todoist_collector.py
github_collector.py
googlefit_collector.py
youtube_collector.py
creator_activity_collector.py


Creator collector tracks:

- posts published
- videos uploaded
- content frequency
- course creation progress

All raw data is inserted into:


activity_log (Bronze)


---

## DuckDB

DuckDB acts as the **local analytical database**.

Advantages:

- Single-file database
- Very low memory footprint
- Extremely fast analytical queries

Database layers:


Bronze
raw activity events

Silver
cleaned / normalized signals

Gold
aggregated daily metrics


Example tables:


activity_log
task_events
coding_events
health_events
creator_events
daily_metrics
daily_score


---

## Metrics Engine

The **Metrics Engine** is a Python transformation layer that runs scheduled analytics.

Responsibilities:

- Transform Bronze → Silver
- Aggregate Silver → Gold
- Compute **daily behavioral metrics**
- Generate **Life Score**

Example computed metrics:


deep_work_minutes
coding_minutes
learning_minutes
steps
sleep_hours
tasks_completed
delegation_closure_rate
creator_posts
content_output_per_week


The engine also calculates:


Life Score (0-100)


including creator productivity signals.

---

## FastAPI Application

FastAPI provides the backend API and serves the dashboard.

Responsibilities:

- Serve dashboard pages
- Provide REST endpoints
- Authenticate users
- Trigger manual data refresh

Example endpoints:


/api/daily_score
/api/focus_metrics
/api/coding_stats
/api/health_metrics
/api/creator_metrics
/api/insights


---

## Dashboard (HTMX + Tailwind)

The LifeOS dashboard is designed to remain **minimal and lightweight**.

Key design choices:

- Server-side rendering
- HTMX for partial updates
- Minimal client-side JavaScript

Dashboard modules:


Daily Life Score
Focus Analytics
Coding Activity
Task Completion
Delegation Status
Health Correlation
Creator Output Dashboard


Creator dashboard includes:

- posts per week
- publishing streak
- course progress
- teaching impact score

---

## Cron Scheduling

System automation relies on **cron jobs**.

Example schedule:


Every 30 minutes
collectors pull latest data

06:00 AM
daily metrics transform

06:10 AM
Life Score computation

06:20 AM
insight generation

06:30 AM
notification delivery


Notifications may be sent via:

- Telegram
- Email

---

# Design Principles

LifeOS architecture follows several core principles.

### Single Responsibility Per Tool

Each tool should solve one clear problem.

Example:


WakaTime → coding activity
Todoist → tasks
Google Fit → health
YouTube → learning signals


Avoid duplicate data sources.

---

### Event-Driven Data Model

Store **atomic behavioral signals** rather than summaries.

Benefits:

- historical analysis
- flexible aggregation
- minimal data loss

---

### Lightweight Frontend

Avoid heavy frontend frameworks.

Use:


HTMX
Server-side templates
TailwindCSS


This keeps memory usage low on the Raspberry Pi.

---

### Modular Collectors

Each integration is independent.

Benefits:

- easy to maintain
- easy to disable failing collectors
- easy to extend with new sources

---

# Security

Security is designed for a **local-first environment**.

Measures include:

- API tokens stored in `.env`
- credentials never committed to repository
- simple authentication for dashboard

Optional improvements:

- reverse proxy
- TLS encryption
- VPN access

---

# Scaling Path

LifeOS is designed for future scaling.

Possible evolution:


Phase 1
Local Raspberry Pi
DuckDB
Single user

Phase 2
Local + Cloud sync
Postgres database

Phase 3
Multi-user SaaS
Databricks analytics
AI insights


Migration path:


DuckDB → Postgres
Local analytics → Cloud pipelines


Collectors remain unchanged to simplify migration.

---

# Summary

LifeOS architecture prioritizes:

- **edge-first processing**
- **low hardware requirements**
- **privacy-first data ownership**
- **modular extensibility**

By combining lightweight collectors, DuckDB analytics, and a minimal FastAPI dashboard, the system transforms everyday behavioral signals into **actionable productivity intelligence** without requiring heavy infrastructure.
What changed (important)

I added Creator Architecture support:

New data sources

LinkedIn

YouTube Creator

Instagram

Udemy

New events

creator_events

New metrics

creator_posts
content_output_per_week
publishing_streak
course_progress
teaching_impact_score

New dashboard module

Creator Output Dashboard
One architecture improvement I would strongly recommend

Add a manual input endpoint because LinkedIn + Instagram APIs are restrictive.

Example:

POST /api/creator/log
{
  "platform": "linkedin",
  "content_type": "post",
  "title": "Databricks optimization tips"
}

This keeps the system simple and Pi-friendly.