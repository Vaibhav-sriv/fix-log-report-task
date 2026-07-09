import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load_report():
    """Read and parse /app/report.json (I/O helper, not a success criterion)."""
    with REPORT.open() as f:
        return json.load(f)


# Verifies instruction.md success criterion 1:
# "/app/report.json exists and contains a single JSON object with the keys
#  total_requests, unique_ips, and top_path."
def test_report_object_with_required_keys():
    """Criterion 1: report exists and is a JSON object with exactly the three keys."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    report = _load_report()
    assert isinstance(report, dict), "report.json must be a single JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        "report must contain exactly total_requests, unique_ips and top_path"
    )


# Verifies instruction.md success criterion 2:
# "total_requests equals the number of requests in the log."
def test_total_requests():
    """Criterion 2: total_requests equals the number of requests in the log (6)."""
    assert _load_report()["total_requests"] == 6


# Verifies instruction.md success criterion 3:
# "unique_ips equals the number of distinct client IP addresses."
def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert _load_report()["unique_ips"] == 3


# Verifies instruction.md success criterion 4:
# "top_path equals the most frequently requested path."
def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path (/index.html)."""
    assert _load_report()["top_path"] == "/index.html"
