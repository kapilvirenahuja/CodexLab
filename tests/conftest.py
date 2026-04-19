from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path
import sys

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.main import app


@pytest.fixture
def sample_tasks() -> list[dict[str, object]]:
    return [
        {
            "id": 1,
            "title": "Write launch plan",
            "description": "Plan the beta rollout and collect feedback.",
            "status": "open",
            "priority": "medium",
            "created_at": "2026-04-19T09:00:00+00:00",
            "completed_at": None,
        },
        {
            "id": 2,
            "title": "Publish report",
            "description": "Share the sprint summary with stakeholders.",
            "status": "done",
            "priority": "high",
            "created_at": "2026-04-18T09:00:00+00:00",
            "completed_at": "2026-04-18T10:00:00+00:00",
        },
        {
            "id": 3,
            "title": "Refine copy",
            "description": "Polish low priority release notes for launch.",
            "status": "open",
            "priority": "low",
            "created_at": "2026-04-17T09:00:00+00:00",
            "completed_at": None,
        },
        {
            "id": 4,
            "title": "Investigate outage",
            "description": "High priority follow-up on the API incident.",
            "status": "open",
            "priority": "high",
            "created_at": "2026-04-16T09:00:00+00:00",
            "completed_at": None,
        },
        {
            "id": 5,
            "title": "Archive docs",
            "description": "Low priority cleanup after release.",
            "status": "done",
            "priority": "low",
            "created_at": "2026-04-15T09:00:00+00:00",
            "completed_at": "2026-04-15T10:00:00+00:00",
        },
    ]


@pytest.fixture
def client() -> Iterator[TestClient]:
    with TestClient(app) as test_client:
        yield test_client
