"""Verifier for dynamo/log-report.

One test per numbered success criterion in instruction.md. Expected values are
computed from environment/access.log, which is fixed and shipped in the image:
6 non-empty lines, 3 distinct client IPs (192.168.0.1, 192.168.0.2, 10.0.0.5),
and /index.html requested 3 times (more than any other path).
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load_report():
    assert REPORT.exists(), "/app/report.json was not created"
    with REPORT.open() as f:
        return json.load(f)


def test_report_is_json_object_with_exact_keys():
    """Criterion 1: /app/report.json exists, parses as JSON, and contains
    exactly the keys total_requests, unique_ips, and top_path."""
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"report.json must contain exactly the keys "
        f"total_requests, unique_ips, top_path; got {sorted(report.keys())}"
    )


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty lines in
    /app/access.log (6)."""
    report = _load_report()
    assert report["total_requests"] == 6, (
        f"expected total_requests == 6, got {report['total_requests']!r}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP
    addresses in /app/access.log (3)."""
    report = _load_report()
    assert report["unique_ips"] == 3, (
        f"expected unique_ips == 3, got {report['unique_ips']!r}"
    )


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path in
    /app/access.log (/index.html, 3 requests)."""
    report = _load_report()
    assert report["top_path"] == "/index.html", (
        f"expected top_path == '/index.html', got {report['top_path']!r}"
    )
