from engines.context_builder import ContextBuilder
from engines.variant_manager import VariantManager


def test_variant_changes_structure_without_ranking() -> None:
    context = ContextBuilder().build(
        {
            "task_objective": "Prepare review packet.",
            "target_audience": "Review board",
            "tone_style": "Technical and audit-oriented",
            "constraints": ["Trace every output to source fields"],
            "output_structure": "Constraints first",
            "risk_level": "High",
            "review_escalation": "Manual review required.",
        }
    )

    content = VariantManager().create_variant_content(context, ["constraints", "task_objective"])

    assert content.startswith("Constraints:")
    assert "Prepare review packet." in content
    assert "score" not in content.lower()
