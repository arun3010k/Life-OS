# 08_life_score_algorithm.md

## Life Score Algorithm — v1 (interpretable, rule-based)

### Purpose
Convert daily signals into a 0–100 Life Score that captures alignment with goals (focus, coding, health, discipline).

### Component weights (v1)
- Focus Score: **30%**
- Coding Score: **20%**
- Sleep / Energy Score: **20%**
- Health Score (steps/exercise): **20%**
- Discipline Score (screen control): **10%**

Total = 100%

### Component definitions & formulas

#### Focus Score (30% weight)
- Based on deep work (protected focus) minutes per day.
- Target deep work = 180 minutes (3 hours) for top score (can be user configurable).
- Formula:

focus_score = min(100, round((deep_work_minutes / 180) * 100))


#### Coding Score (20% weight)
- Based on coding minutes from WakaTime.
- Target coding = 180 minutes (3 hours) for top score.

coding_score = min(100, round((coding_minutes / 180) * 100))


#### Sleep / Energy Score (20% weight)
- Based on sleep hours and (optionally) resting HR.
- Ideal sleep: 7–8 hours.
- Example scoring:
- sleep >= 7 and <= 8 → 100
- sleep 6–7 → 70
- sleep 5–6 → 50
- sleep < 5 → 20

sleep_score = mapped value (0–100)


#### Health Score (20% weight)
- Based on steps or exercise minutes.
- Example target steps = 8000.

health_score = min(100, round((steps / 8000) * 100))


#### Discipline Score (10% weight)
- Measures distracting screen time (YouTube/entertainment/ social) during non-work hours (evenings).
- Lower distracting_minutes => higher score.
- Example buckets:
  - distracting_minutes <= 60 -> 100
  - <= 120 -> 80
  - <= 180 -> 50
  - > 180 -> 20

discipline_score = mapped value (0–100)


### Final LifeScore

life_score = round(
0.30 * focus_score +
0.20 * coding_score +
0.20 * sleep_score +
0.20 * health_score +
0.10 * discipline_score
)


### Notes & Tuning
- Targets (e.g., 180 min) user-configurable per persona.
- Use rolling averages (3-day / 7-day) to reduce noise in insight messages.
- Log intermediate scores for debugging and transparency in dashboard.

### Example (calculation)
- deep_work = 120 min → focus_score = (120/180)*100 = 66
- coding = 150 min → coding_score = 83
- sleep = 7 hrs → sleep_score = 100
- steps = 6000 → health_score = 75
- distracting = 150 min → discipline_score = 50

life_score = 0.3*66 + 0.2*83 + 0.2*100 + 0.2*75 + 0.1*50 = 19.8 +16.6 +20 +15 +5 = 76.4 ->




-----------------

# 08_life_score_algorithm.md

# LifeOS — Life Score Algorithm (v1)

## Overview

The **Life Score** converts daily behavioral signals into a **single score between 0 and 100**.

The goal of the score is to measure how well the day aligned with key life priorities:

- Focused work
- Coding / technical learning
- Sleep and energy
- Physical health
- Discipline and screen control
- Knowledge sharing / creator progress

The algorithm is intentionally **rule-based and interpretable**, allowing the user to clearly understand how each behavior impacts the final score.

The score is computed once per day during the **daily metrics pipeline**.

---

# Component Weights (v1)

| Component | Weight |
|-----------|--------|
| Focus Score | 25% |
| Coding Score | 20% |
| Sleep / Energy Score | 15% |
| Health Score | 15% |
| Discipline Score | 10% |
| Creator Score | 15% |

Total = **100%**

This model reflects the importance of:

- sustained deep work
- continuous technical learning
- physical energy
- digital discipline
- long-term creator growth

---

# Component Definitions & Formulas

## 1. Focus Score (25%)

Measures protected **deep work time**.

Target deep work:


180 minutes (3 hours)


Formula:


focus_score = min(100, round((deep_work_minutes / 180) * 100))


Examples:

| Deep Work | Score |
|-----------|------|
| 60 min | 33 |
| 120 min | 66 |
| 180 min | 100 |

---

# 2. Coding Score (20%)

Measures technical development through **coding activity**.

Source:


WakaTime


Target coding time:


180 minutes


Formula:


coding_score = min(100, round((coding_minutes / 180) * 100))


Examples:

| Coding | Score |
|------|------|
| 60 min | 33 |
| 120 min | 66 |
| 180 min | 100 |

---

# 3. Sleep / Energy Score (15%)

Measures recovery and energy levels.

Ideal sleep:


7 – 8 hours


Example scoring:

| Sleep Hours | Score |
|-------------|------|
| 7 – 8 | 100 |
| 6 – 7 | 70 |
| 5 – 6 | 50 |
| < 5 | 20 |


sleep_score = mapped value (0–100)


Future versions may also incorporate:

- resting heart rate
- sleep quality metrics

---

# 4. Health Score (15%)

Measures daily physical activity.

Primary signal:


daily steps


Target:


8000 steps


Formula:


health_score = min(100, round((steps / 8000) * 100))


Examples:

| Steps | Score |
|------|------|
| 3000 | 37 |
| 6000 | 75 |
| 8000+ | 100 |

---

# 5. Discipline Score (10%)

Measures **screen discipline and distraction control**.

Signals:

- YouTube watch time
- entertainment browsing
- social media scrolling

Example buckets:

| Distracting Minutes | Score |
|--------------------|------|
| <= 60 | 100 |
| <= 120 | 80 |
| <= 180 | 50 |
| > 180 | 20 |


discipline_score = mapped value (0–100)


Goal:

Maintain controlled entertainment usage to protect focus.

---

# 6. Creator Score (15%)

Measures consistency in **knowledge sharing and content creation**, supporting the long-term goal of building **secondary income streams**.

Platforms considered:

- LinkedIn
- YouTube
- Instagram
- Udemy courses
- blog posts

Signals:

- content_published
- publishing_streak
- course_creation_progress

Example scoring model:

| Activity | Score |
|---------|------|
| No content | 0 |
| 1 post/video | 60 |
| 2+ content pieces | 100 |

Formula:


creator_score = min(100, content_published * 60)


Additional bonus:


+20 if course progress updated


Example:

| Content | Score |
|--------|------|
| 0 | 0 |
| 1 | 60 |
| 2 | 100 |

Purpose:

Encourage:

- consistent knowledge sharing
- teaching as a learning multiplier
- development of passive income streams

---

# Final Life Score

The final score combines all components using weighted averages.


life_score = round(
0.25 * focus_score +
0.20 * coding_score +
0.15 * sleep_score +
0.15 * health_score +
0.10 * discipline_score +
0.15 * creator_score
)


Score range:


0 – 100


---

# Example Calculation

Example daily signals:


deep_work_minutes = 120
coding_minutes = 150
sleep_hours = 7
steps = 6000
distracting_minutes = 150
content_published = 1


Component scores:


focus_score = 66
coding_score = 83
sleep_score = 100
health_score = 75
discipline_score = 50
creator_score = 60


Final calculation:


life_score =
0.2566 +
0.2083 +
0.15100 +
0.1575 +
0.1050 +
0.1560

= 16.5 + 16.6 + 15 + 11.25 + 5 + 9
= 73.35


Final Life Score:


73


Interpretation:


Moderately productive day


---

# Score Interpretation

| Score | Meaning |
|------|--------|
| 90 – 100 | Exceptional day |
| 80 – 89 | Highly productive |
| 60 – 79 | Good progress |
| 40 – 59 | Needs improvement |
| < 40 | Disrupted day |

---

# Tuning & Personalization

Targets should be configurable.

Examples:


deep_work_target
coding_target
steps_target
distraction_limits


Different personas may use different configurations:

| Persona | Focus Target |
|-------|------|
| Developer | 3 hrs |
| Student | 4 hrs |
| Team Lead | 2 hrs |

---

# Noise Reduction

To avoid daily fluctuations, LifeOS also tracks:


3-day rolling average
7-day rolling average


These averages power:

- weekly insights
- behavioral trend analysis

---

# Transparency Principle

LifeOS intentionally logs **all intermediate scores** so the user can understand how the Life Score was computed.

Stored fields:


focus_score
coding_score
sleep_score
health_score
discipline_score
creator_score
life_score


This makes the system **auditable and explainable**.

---

# Summary

The Life Score algorithm converts daily signals into a unified productivity metric that captures progress across:

- focus and deep work
- technical learning
- sleep and physical health
- digital discipline
- creator growth and knowledge sharing

This enables LifeOS to function as a **personal productivity intelligence system**, guiding users toward consistent progress in work, learning, health, and long-term career development.
Important improvement you should consider later (v2 algorithm)

Once you collect 3–4 weeks of data, you can upgrade to adaptive scoring:

Example:

if exam_preparation_mode = true:
    learning_weight = 35%
    creator_weight = 5%

This will make LifeOS feel much smarter and personalized.