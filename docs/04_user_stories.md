# 04_user_stories.md

## Primary user personas
- **Solo Developer / Learner** — needs to preserve deep work, measure coding & study time, and track career progress.
- **Team Lead** — delegates tasks to junior devs and needs to see delegation status (future multi-user).
- **Student (IIT Madras)** — balancing coursework + job prep, needs reliable daily routine.

## User Stories (v1 MVP)

### 1. Focus & Deep Work
**As a** developer  
**I want** the system to record deep work sessions and interruptions  
**So that** I can see how much focused time I get each day.

### 2. Life Score
**As a** user  
**I want** a single daily Life Score  
**So that** I understand if my day aligned with my goals.

### 3. Coding Tracking
**As a** developer  
**I want** WakaTime integrated to show coding minutes and languages  
**So that** I can track technical practice and progress.

### 4. Task Management
**As a** user  
**I want** Todoist tasks and Linear tickets to be ingested  
**So that** my dashboard shows tasks completed and delegated tasks outstanding.

### 5. Delegation Alerts
**As a** team lead  
**I want** automated alerts when delegated tasks are overdue  
**So that** I can follow up without constantly checking.

### 6. Health Signals
**As a** user  
**I want** steps and sleep data included  
**So that** I can correlate energy to productivity.

### 7. Lightweight Local Dashboard
**As a** user  
**I want** the dashboard accessible on local network (Pi)  
**So that** I can see my analytics anytime without cloud dependency.

### 8. Insight Notifications
**As a** user  
**I want** a short daily insight message (telegram/email)  
**So that** I get an actionable summary without opening UI.

### 9. Data Privacy
**As a** user  
**I want** data stored locally by default  
**So that** my personal signals remain private.




------------------------------------------------------------

# LifeOS — Primary User Personas

## Solo Developer / Learner
A developer who wants to improve focus, learning consistency, and long-term career progress.

Needs:

- Protection of daily deep work time
- Tracking of coding and learning hours
- Visibility into productivity trends
- Progress tracking toward career goals

---

## Team Lead (Future Multi-User)

An engineer responsible for delegating work to junior developers.

Needs:

- Visibility into delegated tasks
- Alerts when tasks are overdue
- Reduced need for manual follow-ups
- Better operational awareness without micromanagement

---

## Student (IIT Madras)

A student balancing academic coursework and career preparation.

Needs:

- Structured daily routines
- Reliable deep work sessions
- Study hour tracking
- Progress monitoring toward certifications and career goals

---

## Creator / Knowledge Sharer

A developer who wants to build a personal brand and create educational content.

Needs:

- Consistent publishing across platforms
- Tracking of content output
- Progress toward course creation
- Visibility into creator growth

---

# LifeOS — User Stories (v1 MVP)

---

# 1. Focus & Deep Work

**As a** developer  
**I want** the system to record deep work sessions and interruptions  
**So that** I can see how much focused time I get each day.

Acceptance Criteria:

- Deep work minutes are recorded daily
- Interruptions are tracked
- Focus consistency is visible per week

---

# 2. Life Score

**As a** user  
**I want** a single daily Life Score  
**So that** I understand if my day aligned with my goals.

Acceptance Criteria:

- Score range between 0–100
- Score reflects focus, learning, health, and productivity signals
- Score history visible over time

---

# 3. Coding Tracking

**As a** developer  
**I want** WakaTime integrated to show coding minutes and languages  
**So that** I can track technical practice and progress.

Acceptance Criteria:

- Daily coding minutes displayed
- Programming languages breakdown shown
- Weekly coding trend available

---

# 4. Task Management

**As a** user  
**I want** Todoist tasks and Linear tickets to be ingested  
**So that** my dashboard shows tasks completed and delegated tasks outstanding.

Acceptance Criteria:

- Tasks synced automatically
- Completed vs pending tasks visible
- Delegated tasks identifiable

---

# 5. Delegation Alerts

**As a** team lead  
**I want** automated alerts when delegated tasks are overdue  
**So that** I can follow up without constantly checking.

Acceptance Criteria:

- Overdue tasks detected automatically
- Alert notification generated
- Delegated tasks listed in dashboard

---

# 6. Health Signals

**As a** user  
**I want** steps and sleep data included  
**So that** I can correlate energy to productivity.

Acceptance Criteria:

- Steps per day tracked
- Sleep duration recorded
- Health metrics correlated with Life Score

---

# 7. Lightweight Local Dashboard

**As a** user  
**I want** the dashboard accessible on the local network (Raspberry Pi)  
**So that** I can see my analytics anytime without cloud dependency.

Acceptance Criteria:

- Dashboard loads under 2 seconds
- Accessible via local IP
- Minimal memory usage

---

# 8. Insight Notifications

**As a** user  
**I want** a short daily insight message via Telegram or email  
**So that** I get an actionable summary without opening the dashboard.

Acceptance Criteria:

- Daily insight generated automatically
- Message includes Life Score and key insights
- Notification sent at a scheduled time

---

# 9. Data Privacy

**As a** user  
**I want** my data stored locally by default  
**So that** my personal signals remain private.

Acceptance Criteria:

- Data stored locally in DuckDB
- No mandatory cloud dependency
- Optional cloud backup supported

---

# 10. Creator Output Tracking (Additional Income Goal)

**As a** developer and content creator  
**I want** the system to track my educational content output  
**So that** I can stay consistent with publishing and build a knowledge-sharing brand.

Acceptance Criteria:

- Content published per week is recorded
- Platforms tracked include LinkedIn, YouTube, and Instagram
- Creator output metrics visible in dashboard

---

# 11. Platform Posting Streak

**As a** content creator  
**I want** to track consecutive weeks of posting content  
**So that** I stay accountable to a consistent publishing schedule.

Acceptance Criteria:

- Weekly posting streak displayed
- Streak resets if no content is published
- Trend visible over time

---

# 12. Course Creation Progress

**As a** knowledge sharer  
**I want** to track progress toward publishing a course  
**So that** I can systematically move from idea to published content.

Acceptance Criteria:

- Course stages tracked (planning → recording → editing → publishing)
- Progress visible in dashboard
- Course milestones recorded

---

# 13. Creator Insight Notifications

**As a** content creator  
**I want** reminders and insights about my publishing activity  
**So that** I maintain consistency even during busy work weeks.

Acceptance Criteria:

- Weekly reminder if no content published
- Insight messages about creator progress
- Creator metrics included in Life Score