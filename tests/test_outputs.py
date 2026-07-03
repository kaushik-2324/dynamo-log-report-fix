import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_report_format():
    """Criterion 1: report.json exists with required keys and types."""
    assert REPORT.exists(), "report.json not found at /app/report.json"
    data = json.loads(REPORT.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"expected keys total_requests, unique_ips, top_path; got {set(data.keys())}"
    )
    assert isinstance(data["total_requests"], int), "total_requests must be an integer"
    assert isinstance(data["unique_ips"], int), "unique_ips must be an integer"
    assert isinstance(data["top_path"], str), "top_path must be a string"


def test_total_requests():
    """Criterion 2: total_requests matches the number of non-empty log lines."""
    data = json.loads(REPORT.read_text())
    expected = sum(1 for line in Path("/app/access.log").read_text().splitlines() if line.strip())
    assert data["total_requests"] == expected, (
        f"expected total_requests={expected}, got {data['total_requests']}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips matches the count of distinct client IPs."""
    data = json.loads(REPORT.read_text())
    ips = {line.split()[0] for line in Path("/app/access.log").read_text().splitlines() if line.strip()}
    assert data["unique_ips"] == len(ips), (
        f"expected unique_ips={len(ips)}, got {data['unique_ips']}"
    )


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path."""
    import re
    from collections import Counter

    data = json.loads(REPORT.read_text())
    paths = Counter()
    for line in Path("/app/access.log").read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    max_count = max(paths.values())
    top_paths = {p for p, c in paths.items() if c == max_count}
    assert data["top_path"] in top_paths, (
        f"expected top_path in {top_paths}, got {data['top_path']!r}"
    )
