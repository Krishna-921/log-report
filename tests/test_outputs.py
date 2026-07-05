import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json not found"
    with REPORT.open() as f:
        return json.load(f)


def test_report_exists():
    """Verify report.json exists."""
    assert REPORT.exists(), "report.json not found"


def test_schema():
    """Verify required JSON keys."""
    data = load_report()
    assert set(data.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }

    assert isinstance(data["total_requests"], int)
    assert isinstance(data["unique_ips"], int)
    assert isinstance(data["top_path"], str)


def test_values():
    """Verify the computed values."""
    data = load_report()
    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"
