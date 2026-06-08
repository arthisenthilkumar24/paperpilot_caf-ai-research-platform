from utils.diff_utils import unified_diff


class VersionController:
    def diff(self, previous: str, current: str) -> list[str]:
        return unified_diff(previous, current)

    def rollback_content(self, selected_version_content: str) -> str:
        return selected_version_content
