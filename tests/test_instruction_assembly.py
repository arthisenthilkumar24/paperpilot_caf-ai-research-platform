from engines.context_builder import ContextBuilder
from engines.instruction_assembler import InstructionAssembler


def test_instruction_assembly_is_deterministic() -> None:
    answers = {
        "task_objective": "Assemble instructions.",
        "target_audience": "Engineers",
        "tone_style": "Professional, precise, implementation-oriented",
        "constraints": ["No AI", "No ranking"],
        "output_structure": "Objective then constraints",
        "risk_level": "Low",
    }
    context = ContextBuilder().build(answers)
    assembler = InstructionAssembler()

    first = assembler.assemble(context)
    second = assembler.assemble(context)

    assert first == second
    assert "Assemble instructions." in first
    assert "- No AI" in first
