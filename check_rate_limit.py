#!/usr/bin/env python3
"""Check GitHub API rate limit and show how much time is left until reset."""

import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone


def get_rate_limit(token=None):
    url = "https://api.github.com/rate_limit"
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as e:
        print(f"Error: HTTP {e.code} - {e.reason}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Error: {e.reason}", file=sys.stderr)
        sys.exit(1)


def format_time_left(reset_timestamp):
    now = datetime.now(timezone.utc)
    reset_time = datetime.fromtimestamp(reset_timestamp, tz=timezone.utc)
    delta = reset_time - now

    if delta.total_seconds() <= 0:
        return "already reset"

    total_seconds = int(delta.total_seconds())
    minutes, seconds = divmod(total_seconds, 60)
    hours, minutes = divmod(minutes, 60)

    parts = []
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    parts.append(f"{seconds}s")

    return " ".join(parts)


def print_resource(name, resource):
    limit = resource["limit"]
    remaining = resource["remaining"]
    reset_ts = resource["reset"]
    time_left = format_time_left(reset_ts)
    reset_time = datetime.fromtimestamp(reset_ts, tz=timezone.utc).strftime(
        "%Y-%m-%d %H:%M:%S UTC"
    )
    used = limit - remaining

    print(f"  {name}:")
    print(f"    Remaining : {remaining}/{limit}  (used {used})")
    print(f"    Resets in : {time_left}  ({reset_time})")


def main():
    token = os.environ.get("GITHUB_TOKEN")
    data = get_rate_limit(token)

    if not token:
        print("Tip: Set GITHUB_TOKEN to get higher rate limits.\n")

    print("GitHub API Rate Limit Status")
    print("=" * 40)

    resources = data.get("resources", {})
    for name in ("core", "search", "graphql", "code_search"):
        if name in resources:
            print_resource(name, resources[name])

    # Print any extra resources not in the known list
    known = {"core", "search", "graphql", "code_search"}
    for name, resource in resources.items():
        if name not in known:
            print_resource(name, resource)


if __name__ == "__main__":
    main()
