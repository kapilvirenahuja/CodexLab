from __future__ import annotations

from app import service


def test_get_tasks_returns_all_tasks_in_status_then_priority_order(
    client, monkeypatch, sample_tasks: list[dict[str, object]]
) -> None:
    monkeypatch.setattr(service, "load_tasks", lambda: sample_tasks)

    response = client.get("/tasks")

    assert response.status_code == 200
    assert [task["id"] for task in response.json()] == [4, 1, 3, 2, 5]


def test_get_tasks_applies_case_insensitive_substring_search_to_title_and_description(
    client, monkeypatch, sample_tasks: list[dict[str, object]]
) -> None:
    monkeypatch.setattr(service, "load_tasks", lambda: sample_tasks)

    response = client.get("/tasks", params={"q": "LAUNCH"})

    assert response.status_code == 200
    assert [task["id"] for task in response.json()] == [1, 3]


def test_get_tasks_combines_status_and_q_filters_and_keeps_bucket_order(
    client, monkeypatch, sample_tasks: list[dict[str, object]]
) -> None:
    monkeypatch.setattr(service, "load_tasks", lambda: sample_tasks)

    response = client.get("/tasks", params={"status": "open", "q": "priority"})

    assert response.status_code == 200
    assert [task["id"] for task in response.json()] == [4, 3]
