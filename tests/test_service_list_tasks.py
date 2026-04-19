from __future__ import annotations

from app import service


def test_list_tasks_returns_all_tasks_in_status_then_priority_order(
    monkeypatch, sample_tasks: list[dict[str, object]]
) -> None:
    monkeypatch.setattr(service, "load_tasks", lambda: sample_tasks)

    result = service.list_tasks()

    assert [task["id"] for task in result] == [4, 1, 3, 2, 5]


def test_list_tasks_filters_q_case_insensitively_across_title_and_description(
    monkeypatch, sample_tasks: list[dict[str, object]]
) -> None:
    monkeypatch.setattr(service, "load_tasks", lambda: sample_tasks)

    result = service.list_tasks(q="LAUNCH")

    assert [task["id"] for task in result] == [1, 3]


def test_list_tasks_combines_status_filter_with_q_and_preserves_sorting(
    monkeypatch, sample_tasks: list[dict[str, object]]
) -> None:
    monkeypatch.setattr(service, "load_tasks", lambda: sample_tasks)

    result = service.list_tasks(status="open", q="priority")

    assert [task["id"] for task in result] == [4, 3]
