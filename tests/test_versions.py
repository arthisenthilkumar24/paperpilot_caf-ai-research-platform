from engines.version_controller import VersionController


def test_version_diff_reports_changes() -> None:
    diff = VersionController().diff("Objective: A", "Objective: B")

    assert any("-Objective: A" == line for line in diff)
    assert any("+Objective: B" == line for line in diff)


def test_rollback_content_is_literal_selected_content() -> None:
    content = "Immutable historical content"

    assert VersionController().rollback_content(content) == content
