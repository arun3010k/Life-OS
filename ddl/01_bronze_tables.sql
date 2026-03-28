-- ==========================================
-- LIFE_OS: BRONZE LAYER (RAW CAPTURE)
-- Executed via scripts/init_db.py
-- ==========================================

-- ==========================================
-- LIFE_OS: BRONZE LAYER (TODOIST)
-- ==========================================
CREATE SCHEMA IF NOT EXISTS bronze;

-- Core entities
CREATE TABLE IF NOT EXISTS bronze.todoist_projects (
    id VARCHAR PRIMARY KEY,
    name VARCHAR,
    parent_id VARCHAR,
    is_archived BOOLEAN
);

CREATE TABLE IF NOT EXISTS bronze.todoist_tasks (
    id VARCHAR PRIMARY KEY,
    content VARCHAR,
    project_id VARCHAR,
    section_id VARCHAR,
    priority INTEGER,
    due_date DATE,
    responsible_uid VARCHAR, 
    created_at TIMESTAMP -- Mapped from API 'added_at'
);

CREATE TABLE IF NOT EXISTS bronze.todoist_completed_tasks (
    id VARCHAR PRIMARY KEY,
    task_id VARCHAR,
    content VARCHAR,
    project_id VARCHAR,
    completed_at TIMESTAMP
);

-- Metadata
CREATE TABLE IF NOT EXISTS bronze.todoist_sections (
    id VARCHAR PRIMARY KEY,
    project_id VARCHAR,
    name VARCHAR,
    order_index INTEGER
);

CREATE TABLE IF NOT EXISTS bronze.todoist_labels (
    id VARCHAR PRIMARY KEY,
    name VARCHAR,
    is_favorite BOOLEAN
);

-- Performance/Karma stats
CREATE TABLE IF NOT EXISTS bronze.todoist_user_stats (
    date DATE PRIMARY KEY,
    karma_score INTEGER,
    completed_count INTEGER
);
-- ------------------------------------------
-- 2. WAKATIME (Coding Velocity)
-- -- ------------------------------------------
-- CREATE TABLE IF NOT EXISTS raw_wakatime_summaries (
--     date DATE PRIMARY KEY,
--     total_seconds INTEGER,
--     languages_json VARCHAR, -- Store breakdown as stringified JSON to save tables
--     categories_json VARCHAR
-- );

-- CREATE TABLE IF NOT EXISTS raw_wakatime_durations (
--     id VARCHAR PRIMARY KEY, -- Generated hash of (date + project + start_time)
--     date DATE,
--     project VARCHAR,
--     start_time TIMESTAMP,
--     duration_seconds INTEGER
-- );

-- CREATE TABLE IF NOT EXISTS raw_wakatime_projects (
--     id VARCHAR PRIMARY KEY,
--     name VARCHAR,
--     repository VARCHAR
-- );

-- -- ------------------------------------------
-- -- 3. CLOCKIFY (Time Auditing)
-- -- ------------------------------------------
-- CREATE TABLE IF NOT EXISTS raw_clockify_time_entries (
--     id VARCHAR PRIMARY KEY,
--     description VARCHAR,
--     project_id VARCHAR,
--     start_time TIMESTAMP,
--     end_time TIMESTAMP,
--     duration_seconds INTEGER
-- );

-- CREATE TABLE IF NOT EXISTS raw_clockify_projects (
--     id VARCHAR PRIMARY KEY,
--     name VARCHAR,
--     client_name VARCHAR
-- );

-- CREATE TABLE IF NOT EXISTS raw_clockify_tags (
--     id VARCHAR PRIMARY KEY,
--     name VARCHAR
-- );

-- -- ------------------------------------------
-- -- 4. YOUTUBE (Learning & Distraction)
-- -- ------------------------------------------
-- CREATE TABLE IF NOT EXISTS raw_youtube_activities (
--     id VARCHAR PRIMARY KEY,
--     video_id VARCHAR,
--     title VARCHAR,
--     channel_title VARCHAR,
--     category_id VARCHAR,
--     published_at TIMESTAMP
-- );

-- CREATE TABLE IF NOT EXISTS raw_youtube_video_categories (
--     id VARCHAR PRIMARY KEY,
--     title VARCHAR
-- );

-- -- NEW: Tracking new video releases from your subscribed channels
-- CREATE TABLE IF NOT EXISTS raw_youtube_subscription_videos (
--     video_id VARCHAR PRIMARY KEY,
--     channel_id VARCHAR,
--     channel_title VARCHAR,
--     title VARCHAR,
--     published_at TIMESTAMP
-- );

-- -- ------------------------------------------
-- -- 5. GOOGLE FIT (Physical Productivity)
-- -- ------------------------------------------
-- CREATE TABLE IF NOT EXISTS raw_gfit_step_count (
--     date DATE PRIMARY KEY,
--     steps INTEGER
-- );

-- CREATE TABLE IF NOT EXISTS raw_gfit_heart_minutes (
--     date DATE PRIMARY KEY,
--     heart_points INTEGER
-- );

-- CREATE TABLE IF NOT EXISTS raw_gfit_weight (
--     date DATE PRIMARY KEY,
--     weight_kg FLOAT
-- );

-- CREATE TABLE IF NOT EXISTS raw_gfit_sleep_sessions (
--     id VARCHAR PRIMARY KEY,
--     start_time TIMESTAMP,
--     end_time TIMESTAMP,
--     sleep_duration_minutes INTEGER
-- );

-- -- ------------------------------------------
-- -- 6. GITHUB (Creator / Output)
-- -- ------------------------------------------
-- CREATE TABLE IF NOT EXISTS raw_github_commits (
--     sha VARCHAR PRIMARY KEY,
--     repository VARCHAR,
--     author_date TIMESTAMP,
--     message VARCHAR
-- );

-- CREATE TABLE IF NOT EXISTS raw_github_pull_requests (
--     id VARCHAR PRIMARY KEY,
--     repository VARCHAR,
--     state VARCHAR,
--     created_at TIMESTAMP,
--     closed_at TIMESTAMP
-- );

-- CREATE TABLE IF NOT EXISTS raw_github_traffic_views (
--     date DATE,
--     repository VARCHAR,
--     count INTEGER,
--     uniques INTEGER,
--     PRIMARY KEY (date, repository)
-- );

-- -- ------------------------------------------
-- -- 7. ACTIVITYWATCH (Catch-All Context)
-- -- Note: Window events can be massive. We extract only the active window.
-- -- ------------------------------------------
-- CREATE TABLE IF NOT EXISTS raw_aw_window_events (
--     id VARCHAR PRIMARY KEY,
--     start_time TIMESTAMP,
--     end_time TIMESTAMP,
--     app_name VARCHAR,
--     duration_seconds INTEGER
-- );

-- CREATE TABLE IF NOT EXISTS raw_aw_afk_events (
--     id VARCHAR PRIMARY KEY,
--     start_time TIMESTAMP,
--     end_time TIMESTAMP,
--     status VARCHAR -- 'afk' or 'not-afk'
-- );