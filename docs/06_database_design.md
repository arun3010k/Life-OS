
---

--- `docs/06_database_design.md` ---
```md
# 06_database_design.md

## Database: DuckDB (single-file) — `life_metrics.duckdb`

Design goals:
- Simple Bronze -> Silver -> Gold flow
- Small rows; use efficient types
- Partition by date where helpful

### Tables (Bronze / Raw events)
```sql
-- activity_log: app/window events (ActivityWatch / AW export)
CREATE TABLE activity_log (
  id UUID PRIMARY KEY,
  user_id TEXT,
  device TEXT,
  source TEXT,          -- e.g., activitywatch, wakatime, clockify, todoist
  app TEXT,
  title TEXT,
  category TEXT,        -- productive / distracting / meeting / coding
  start_ts TIMESTAMP,
  end_ts TIMESTAMP,
  duration_min INTEGER,
  raw JSON              -- raw payload for auditing
);

-- coding_activity: WakaTime daily summaries (also keep raw)
CREATE TABLE coding_activity (
  id UUID PRIMARY KEY,
  user_id TEXT,
  date DATE,
  minutes INTEGER,
  language TEXT,
  project TEXT,
  raw JSON
);

-- time_entries: Clockify / manual entries
CREATE TABLE time_entries (
  id UUID PRIMARY KEY,
  user_id TEXT,
  start_ts TIMESTAMP,
  end_ts TIMESTAMP,
  duration_min INTEGER,
  project TEXT,
  billable BOOLEAN,
  description TEXT,
  source TEXT
);

-- tasks: Todoist / Linear
CREATE TABLE tasks (
  id TEXT PRIMARY KEY,
  user_id TEXT,
  source TEXT,
  title TEXT,
  project TEXT,
  created_ts TIMESTAMP,
  completed_ts TIMESTAMP,
  status TEXT,
  assignee TEXT,
  raw JSON
);

-- health
CREATE TABLE health (
  id UUID PRIMARY KEY,
  user_id TEXT,
  date DATE,
  steps INTEGER,
  sleep_hours REAL,
  resting_hr INTEGER,
  raw JSON
);

-- habits
CREATE TABLE habits (
  id UUID PRIMARY KEY,
  user_id TEXT,
  date DATE,
  habit_name TEXT,
  completed BOOLEAN
);



Tables (Silver / derived)

-- session-level transforms (e.g., merge small activity rows into sessions)
CREATE TABLE sessions AS
SELECT user_id, source, app, MIN(start_ts) AS start_ts, MAX(end_ts) AS end_ts,
       SUM(duration_min) AS duration_min
FROM activity_log
GROUP BY user_id, source, app, DATE(start_ts);

-- daily aggregates (silver -> gold)
CREATE TABLE daily_metrics AS
SELECT user_id, DATE(start_ts) AS date,
       SUM(CASE WHEN category='productive' THEN duration_min ELSE 0 END) AS productive_minutes,
       SUM(CASE WHEN category='distracting' THEN duration_min ELSE 0 END) AS distracting_minutes,
       SUM(CASE WHEN source='wakatime' THEN duration_min ELSE 0 END) AS coding_minutes,
       SUM(CASE WHEN source='clockify' THEN duration_min ELSE 0 END) AS manual_minutes
FROM activity_log
GROUP BY user_id, DATE(start_ts);


Gold tables

CREATE TABLE daily_score (
  user_id TEXT,
  date DATE,
  focus_score INTEGER,
  coding_score INTEGER,
  sleep_score INTEGER,
  discipline_score INTEGER,
  life_score INTEGER,
  PRIMARY KEY (user_id, date)
);



Indexing & Practical Tips

Keep DuckDB file compressed via vacuum/compact occasionally.

Avoid wide JSON queries in production queries—prefetch fields into columns when needed.

Keep retention policy for Bronze (raw) rows > 90 days; aggregate to monthly summaries after that.

Example ETL Flow (daily)

Collect new events → append to activity_log

Run transform to create sessions

Compute daily_metrics from sessions + coding_activity + health

Compute daily_score using life_score algorithm

Update dashboards and send reports




---------------------------------------------------------



# 06_database_design.md

## Database: DuckDB (single-file) — `life_metrics.duckdb`

Design goals:

- Simple Bronze → Silver → Gold data flow
- Small rows with efficient column types
- Minimal memory footprint for Raspberry Pi Zero 2 W
- Partition or group by date where helpful
- Track productivity, learning, health, and creator output

---

# Tables (Bronze / Raw Events)

These tables store **raw behavioral signals from external sources**.

Raw events should be append-only.

---

## activity_log

App / window activity events (ActivityWatch or exported data).

```sql
CREATE TABLE activity_log (
  id UUID PRIMARY KEY,
  user_id TEXT,
  device TEXT,
  source TEXT,          -- activitywatch, wakatime, clockify
  app TEXT,
  title TEXT,
  category TEXT,        -- productive / distracting / meeting / coding
  start_ts TIMESTAMP,
  end_ts TIMESTAMP,
  duration_min INTEGER,
  raw JSON
);
coding_activity

WakaTime coding summaries.

CREATE TABLE coding_activity (
  id UUID PRIMARY KEY,
  user_id TEXT,
  date DATE,
  minutes INTEGER,
  language TEXT,
  project TEXT,
  raw JSON
);
time_entries

Manual timers (Clockify or manual entries).

CREATE TABLE time_entries (
  id UUID PRIMARY KEY,
  user_id TEXT,
  start_ts TIMESTAMP,
  end_ts TIMESTAMP,
  duration_min INTEGER,
  project TEXT,
  billable BOOLEAN,
  description TEXT,
  source TEXT
);
tasks

Task management events (Todoist / Linear).

CREATE TABLE tasks (
  id TEXT PRIMARY KEY,
  user_id TEXT,
  source TEXT,
  title TEXT,
  project TEXT,
  created_ts TIMESTAMP,
  completed_ts TIMESTAMP,
  status TEXT,
  assignee TEXT,
  raw JSON
);
health

Health signals (Google Fit or wearable devices).

CREATE TABLE health (
  id UUID PRIMARY KEY,
  user_id TEXT,
  date DATE,
  steps INTEGER,
  sleep_hours REAL,
  resting_hr INTEGER,
  raw JSON
);
habits

Habit tracking data (Loop Habit Tracker export).

CREATE TABLE habits (
  id UUID PRIMARY KEY,
  user_id TEXT,
  date DATE,
  habit_name TEXT,
  completed BOOLEAN
);
Creator Economy Tracking (Additional Income System)

To address the additional income challenge, LifeOS tracks creator activity such as educational content production and course creation.

These signals allow LifeOS to measure:

content creation consistency

teaching activity

passive income progress

creator_activity

Tracks individual content pieces published across platforms.

CREATE TABLE creator_activity (
  id UUID PRIMARY KEY,
  user_id TEXT,
  platform TEXT,          -- linkedin, youtube, instagram, blog
  content_type TEXT,      -- post, video, reel, article
  title TEXT,
  published_ts TIMESTAMP,
  url TEXT,
  raw JSON
);
creator_metrics

Tracks performance signals for creator content.

CREATE TABLE creator_metrics (
  id UUID PRIMARY KEY,
  user_id TEXT,
  platform TEXT,
  date DATE,
  views INTEGER,
  likes INTEGER,
  comments INTEGER,
  shares INTEGER,
  followers_gained INTEGER,
  raw JSON
);
courses

Tracks course creation progress (e.g., Udemy).

CREATE TABLE courses (
  id UUID PRIMARY KEY,
  user_id TEXT,
  platform TEXT,       -- udemy / personal site
  course_name TEXT,
  status TEXT,         -- planning / recording / editing / published
  created_ts TIMESTAMP,
  published_ts TIMESTAMP,
  price REAL,
  raw JSON
);
Tables (Silver / Derived)

Silver tables transform raw events into structured analytics-friendly datasets.

sessions

Merge small activity rows into larger sessions.

CREATE TABLE sessions AS
SELECT
  user_id,
  source,
  app,
  MIN(start_ts) AS start_ts,
  MAX(end_ts) AS end_ts,
  SUM(duration_min) AS duration_min
FROM activity_log
GROUP BY user_id, source, app, DATE(start_ts);
daily_metrics

Aggregated productivity signals.

CREATE TABLE daily_metrics AS
SELECT
  user_id,
  DATE(start_ts) AS date,

  SUM(CASE WHEN category='productive'
      THEN duration_min ELSE 0 END) AS productive_minutes,

  SUM(CASE WHEN category='distracting'
      THEN duration_min ELSE 0 END) AS distracting_minutes,

  SUM(CASE WHEN source='wakatime'
      THEN duration_min ELSE 0 END) AS coding_minutes,

  SUM(CASE WHEN source='clockify'
      THEN duration_min ELSE 0 END) AS manual_minutes

FROM activity_log
GROUP BY user_id, DATE(start_ts);
creator_daily_metrics

Aggregates creator output.

CREATE TABLE creator_daily_metrics AS
SELECT
  user_id,
  DATE(published_ts) AS date,
  COUNT(*) AS content_published
FROM creator_activity
GROUP BY user_id, DATE(published_ts);
Gold Tables (Final Analytics)

Gold tables store final metrics used by the dashboard.

daily_score

Core LifeOS score table.

CREATE TABLE daily_score (
  user_id TEXT,
  date DATE,
  focus_score INTEGER,
  coding_score INTEGER,
  sleep_score INTEGER,
  discipline_score INTEGER,
  creator_score INTEGER,
  life_score INTEGER,
  PRIMARY KEY (user_id, date)
);

Score components may include:

focus consistency

coding time

health signals

discipline habits

creator productivity

weekly_creator_summary

Tracks creator growth and consistency.

CREATE TABLE weekly_creator_summary (
  user_id TEXT,
  week_start DATE,
  content_count INTEGER,
  total_views INTEGER,
  follower_growth INTEGER,
  PRIMARY KEY (user_id, week_start)
);
Indexing & Practical Tips

To maintain performance on Raspberry Pi hardware:

Periodically compact the DuckDB database

Avoid heavy JSON queries in production

Extract frequently used JSON fields into columns

Example:

VACUUM;
Data Retention Policy

Bronze (raw events)

retain > 90 days

Older raw data may be summarized.

Example monthly aggregation:

monthly_productivity_summary
monthly_creator_summary
Example ETL Flow (Daily)

Step 1

Collect new events
→ append to activity_log
→ append to creator_activity

Step 2

Run transforms
→ create sessions
→ compute daily_metrics
→ compute creator_daily_metrics

Step 3

Compute daily_score
(using Life Score algorithm)

Step 4

Update dashboard views

Step 5

Generate daily insights
→ send notification (Telegram / email)
Summary

The LifeOS database design supports tracking of:

focus and productivity signals

coding activity

task management

health and habits

creator output and knowledge sharing

By combining these signals inside DuckDB, LifeOS can generate a unified Life Score and provide actionable insights for improving:

productivity

learning progress

health consistency

creator growth

long-term career development


---

### Key additions for your **Additional Income Problem**

New tables:


creator_activity
creator_metrics
courses
creator_daily_metrics
weekly_creator_summary


New Life Score signal:


creator_score


These allow LifeOS to measure:

- **content publishing consistency**
- **course creation progress**
- **teaching impact**
- **passive income growth**
