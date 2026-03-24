# a

## check_rate_limit.py

Shows how much time is left until the GitHub API rate limit resets.

### Usage

```bash
# Unauthenticated (60 requests/hour limit)
python3 check_rate_limit.py

# Authenticated (5000 requests/hour limit)
GITHUB_TOKEN=<your_token> python3 check_rate_limit.py
```

### Example output

```
GitHub API Rate Limit Status
========================================
  core:
    Remaining : 4500/5000  (used 500)
    Resets in : 29m 59s  (2026-03-24 04:57:11 UTC)
  search:
    Remaining : 30/30  (used 0)
    Resets in : 29m 59s  (2026-03-24 04:57:11 UTC)
  graphql:
    Remaining : 5000/5000  (used 0)
    Resets in : 29m 59s  (2026-03-24 04:57:11 UTC)
```