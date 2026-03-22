# LifeOS — Metrics Dictionary

## Purpose

The Metrics Dictionary defines every metric used within LifeOS.

It ensures:

- consistent metric definitions
- reproducible analytics
- easier debugging and validation
- clear understanding of dashboard values

Metrics are grouped into the following categories:

1. Focus Metrics
2. Coding / Learning Metrics
3. Health Metrics
4. Discipline Metrics
5. Task & Productivity Metrics
6. Creator / Knowledge Sharing Metrics
7. System Metrics

All metrics ultimately feed into:


daily_metrics
daily_score


tables within DuckDB.

---

# 1. Focus Metrics

These metrics measure **deep work and concentration quality**.

---

### deep_work_minutes

**Definition**

Total minutes spent in focused work sessions during the day.

**Source**


ActivityWatch
Clockify


**Formula**


sum(duration_min)
WHERE category = 'productive'


**Usage**

Used in:

- focus_score calculation
- deep work analytics

---

### productive_minutes

**Definition**

Total minutes classified as productive activity.

Includes:

- coding
- studying
- project work
- documentation

**Source**


activity_log.category = 'productive'


---

### distracting_minutes

**Definition**

Total minutes spent in distracting activities.

Examples:

- social media
- entertainment browsing
- unrelated browsing

**Source**


activity_log.category = 'distracting'


---

### focus_ratio

**Definition**

Ratio of productive time to total tracked time.

**Formula**


focus_ratio =
productive_minutes /
(productive_minutes + distracting_minutes)


---

# 2. Coding & Learning Metrics

These metrics measure **technical development and skill growth**.

---

### coding_minutes

**Definition**

Total minutes spent writing code.

**Source**


WakaTime


**Usage**

Feeds:

- coding_score
- coding analytics dashboard

---

### coding_sessions

**Definition**

Number of coding sessions per day.

Derived from:


coding_activity table


---

### languages_used

**Definition**

Number of distinct programming languages used during the day.

**Source**


coding_activity.language


---

### learning_minutes

**Definition**

Minutes spent on structured learning.

Includes:

- technical tutorials
- certification preparation
- documentation reading

**Sources**


YouTube watch history
manual logging


---

### study_sessions

**Definition**

Number of learning sessions recorded in a day.

---

# 3. Health Metrics

These metrics capture **physical health and energy signals**.

---

### steps

**Definition**

Total number of steps recorded for the day.

**Source**


Google Fit


---

### sleep_hours

**Definition**

Total hours slept the previous night.

**Source**


Google Fit


---

### resting_heart_rate

**Definition**

Average resting heart rate for the day.

**Source**


wearable device


---

### health_score

Derived metric used in Life Score algorithm.

Based on:


steps
exercise_minutes


---

# 4. Discipline Metrics

These metrics measure **digital discipline and distraction control**.

---

### entertainment_minutes

**Definition**

Minutes spent watching entertainment content.

Examples:

- YouTube
- streaming platforms

---

### social_media_minutes

**Definition**

Time spent on social media platforms.

Examples:

- Instagram
- LinkedIn browsing
- Twitter

---

### distracting_minutes

Combined distraction time across apps.

Used in:


discipline_score


---

### discipline_score

Derived metric representing ability to control digital distractions.

Based on:


distracting_minutes


---

# 5. Task & Productivity Metrics

These metrics track **task execution and operational productivity**.

---

### tasks_created

Number of new tasks created.

Source:


Todoist
Linear


---

### tasks_completed

Number of tasks completed.

Formula:


count(tasks.completed_ts)


---

### delegation_tasks

Number of tasks assigned to other people.

---

### delegation_closure_rate

Measures how efficiently delegated work is completed.

Formula:


tasks_completed_by_assignee /
tasks_delegated


---

### task_completion_rate

Measures how many planned tasks were completed.

Formula:


tasks_completed /
tasks_created


---

# 6. Creator & Knowledge Sharing Metrics

These metrics track **content creation and passive income development**.

They directly address the problem of **inconsistent social media content and course creation**.

---

### content_published

Total number of content pieces published per day.

Includes:

- LinkedIn posts
- YouTube videos
- Instagram posts
- blog articles

Source:


creator_activity table


---

### creator_posts

Number of short-form posts published.

Examples:

- LinkedIn posts
- Instagram posts

---

### videos_published

Number of videos published.

Examples:

- YouTube
- educational clips

---

### publishing_streak

Number of consecutive days or weeks with at least one published content piece.

Used to measure **creator consistency**.

---

### course_progress

Tracks progress toward course creation.

Values:


0 = not started
1 = planning
2 = recording
3 = editing
4 = published


Source:


courses table


---

### teaching_impact_score

Measures engagement of educational content.

Signals:


views
likes
comments
followers_gained


Example formula:


teaching_impact_score =
0.4 * normalized_views +
0.3 * engagement_rate +
0.3 * follower_growth


---

# 7. Derived Life Score Metrics

These metrics are produced by the **Life Score Algorithm**.

---

### focus_score

Derived from:


deep_work_minutes


---

### coding_score

Derived from:


coding_minutes


---

### sleep_score

Derived from:


sleep_hours


---

### health_score

Derived from:


steps
exercise


---

### discipline_score

Derived from:


distracting_minutes


---

### creator_score

Derived from:


content_published
course_progress


---

### life_score

Final daily score representing overall productivity alignment.

Formula:


life_score =
weighted sum of component scores


Range:


0 – 100


Stored in:


daily_score table


---

# 8. System Metrics

These metrics measure **LifeOS system health**.

---

### collector_success_rate

Percentage of successful API data pulls.

Formula:


successful_collectors /
total_collectors


---

### dashboard_load_time

Time required to load the dashboard.

Target:


< 2 seconds


---

### memory_usage_mb

RAM used by LifeOS services.

Target:


< 200 MB


---

### daily_pipeline_duration

Total runtime of daily analytics pipeline.

Target:


< 30 minutes


---

# Summary

The LifeOS Metrics Dictionary standardizes all signals used by the system.

It defines metrics across:

- focus and productivity
- coding and learning
- physical health
- digital discipline
- task execution
- creator output
- system reliability

These metrics power the **Life Score algorithm**, dashboards, and insight generation, enabling LifeOS to function as a **personal productivity intelligence platform**.
Why this document is important for your project

This file acts as the analytics contract between:

Collectors
↓
DuckDB tables
↓
Metrics engine
↓
Life Score algorithm
↓
Dashboard

Without a metrics dictionary, analytics systems quickly become inconsistent.