# 10_testing_strategy.md

## Testing Strategy

### Goals
- Ensure correctness of metric calculations (life score)
- Ensure reliability of collectors (idempotency, error handling)
- Ensure Pi runs within memory constraints and performs daily aggregation in required time
- Validate dashboard correctness

### Test Types

#### Unit Tests
- **Metrics calculations** (focus_score, coding_score, life_score), boundary cases and typical cases
- **Small utility code** (time parsers, category mapping)

#### Integration Tests
- **Collector -> DB**: simulate a collector payload, verify `activity_log` row inserted
- **ETL pipeline**: insert sample raw events and run daily transform; assert `daily_metrics`/`daily_score` correctness
- **API endpoints**: verify `GET /metrics/today`, `GET /insights/today` responses

#### End-to-End (E2E) Tests
- Simulate daily flow for a user: activity events + coding + tasks + health -> run daily aggregate -> verify dashboard payload.

#### Performance & Resource Tests
- **Memory profiling**: run on Pi to confirm resident set size < budget (target < ~200 MB free)
- **Aggregation runtime**: ensure daily transform completes within acceptable time (< 2–3 minutes)
- **Collector rate**: ensure collectors respect upstream rate limits and backoff

#### Security Tests
- Verify `.env` tokens not committed
- Endpoints require valid auth token
- Basic rate-limiting tests

### Test Automation & CI
- Use GitHub Actions for:
  - Unit tests on each PR
  - Linting (black / isort / flake8)
  - Run core integration tests using small DuckDB test DB
- For Pi-specific resource tests, run in the Pi environment or simulate container with constrained memory.

### Test Data
- Use synthetic datasets that reflect real user patterns (coding sessions, browsing sessions, YouTube patterns)
- Provide fixtures for multiple scenarios (high distraction night, high focus day, low sleep).

### Acceptance Criteria (v1)
- LifeScore computed and matches expected value for sample datasets
- Collectors complete without error for daily run
- Dashboard endpoints return summary within 200ms for cached results
- Daily transform completes in under target time on Pi