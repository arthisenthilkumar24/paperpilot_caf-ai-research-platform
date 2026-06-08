DEFAULT_CONTEXT = {
    "context_id": "CTX-CAF-0427",
    "task_objective": "Assemble a research-grade implementation instruction from validated project inputs.",
    "target_audience": "Internal engineering and research operations teams",
    "tone_style": "Professional, precise, implementation-oriented",
    "constraints": ["No chatbot layout", "Human-controlled workflow", "No automatic variant ranking"],
    "output_structure": "Objective, Inputs, Constraints, Template Blocks, Final Instruction, Review Notes",
    "risk_level": "Medium",
    "review_escalation": "",
    "template_id": "TPL-RESEARCH-V3",
}

WORKSPACE_METRICS = [
    {"label": "Contexts", "value": "42", "caption": "Normalized objects"},
    {"label": "Templates", "value": "9", "caption": "Assembly schemas"},
    {"label": "Versions", "value": "128", "caption": "Immutable records"},
    {"label": "Variants", "value": "31", "caption": "Unranked options"},
    {"label": "Signals", "value": "216", "caption": "Human feedback"},
]

QUESTION_SECTIONS = [
    {
        "title": "Task Objective",
        "required": "Required",
        "expanded": True,
        "description": "Define the explicit purpose of the instruction artifact.",
        "fields": [
            {
                "key": "task_objective",
                "label": "Primary objective",
                "type": "textarea",
                "default": DEFAULT_CONTEXT["task_objective"],
            }
        ],
    },
    {
        "title": "Target Audience",
        "required": "Required",
        "expanded": True,
        "description": "Identify who will use or review the assembled instruction.",
        "fields": [
            {
                "key": "target_audience",
                "label": "Audience profile",
                "type": "text",
                "default": DEFAULT_CONTEXT["target_audience"],
            }
        ],
    },
    {
        "title": "Tone & Style",
        "required": "Required",
        "expanded": False,
        "description": "Choose a consistent communication mode for the output.",
        "fields": [
            {
                "key": "tone_style",
                "label": "Tone preset",
                "type": "select",
                "default": DEFAULT_CONTEXT["tone_style"],
                "options": [
                    "Professional, precise, implementation-oriented",
                    "Research-focused and concise",
                    "Technical and audit-oriented",
                    "Executive summary style",
                ],
            }
        ],
    },
    {
        "title": "Constraints",
        "required": "Required",
        "expanded": False,
        "description": "Select non-negotiable boundaries for assembly.",
        "fields": [
            {
                "key": "constraints",
                "label": "Constraint set",
                "type": "multiselect",
                "default": DEFAULT_CONTEXT["constraints"],
                "options": [
                    "No chatbot layout",
                    "Human-controlled workflow",
                    "No automatic variant ranking",
                    "No autonomous optimization",
                    "Trace every output to source fields",
                    "Manual review before export",
                ],
            }
        ],
    },
    {
        "title": "Output Structure",
        "required": "Optional",
        "expanded": False,
        "description": "Define the section order for deterministic assembly.",
        "fields": [
            {
                "key": "output_structure",
                "label": "Instruction structure",
                "type": "textarea",
                "default": DEFAULT_CONTEXT["output_structure"],
            }
        ],
    },
    {
        "title": "Risk Level",
        "required": "Required",
        "expanded": False,
        "description": "Set the workflow review posture.",
        "fields": [
            {
                "key": "risk_level",
                "label": "Risk classification",
                "type": "select",
                "default": DEFAULT_CONTEXT["risk_level"],
                "options": ["Low", "Medium", "High", "Critical"],
            }
        ],
    },
]

TEMPLATE_BLOCKS = [
    {"name": "Objective", "placeholder": "{{ task_objective }}", "source": "context"},
    {"name": "Audience", "placeholder": "{{ target_audience }}", "source": "context"},
    {"name": "Tone", "placeholder": "{{ tone_style }}", "source": "context"},
    {"name": "Constraints", "placeholder": "{{ constraints[] }}", "source": "context"},
    {"name": "Output", "placeholder": "{{ output_structure }}", "source": "template"},
    {"name": "Review Policy", "placeholder": "{{ deterministic_policy }}", "source": "system"},
]

VERSIONS = [
    {"id": "v1.4.2", "title": "Constraint block tightened", "time": "2026-05-23 09:42", "description": "Added explicit no-ranking policy.", "badge": "Immutable"},
    {"id": "v1.4.1", "title": "Audience field updated", "time": "2026-05-22 16:10", "description": "Changed audience to engineering operations.", "badge": "Reviewed"},
    {"id": "v1.4.0", "title": "Template v3 applied", "time": "2026-05-21 11:28", "description": "Migrated instruction structure to Research Brief v3.", "badge": "Baseline"},
]

VARIANTS = [
    {"name": "Base", "description": "Primary assembled instruction.", "status": "Selected", "parent": "None", "structure": "Objective -> Inputs -> Constraints -> Output"},
    {"name": "Variant A", "description": "Constraint-first structure.", "status": "Candidate", "parent": "Base", "structure": "Constraints -> Objective -> Inputs -> Output"},
    {"name": "Variant B", "description": "Audit-first structure.", "status": "Candidate", "parent": "Base", "structure": "Traceability -> Objective -> Constraints -> Output"},
    {"name": "Variant C", "description": "Implementation-first structure.", "status": "Candidate", "parent": "Variant A", "structure": "Inputs -> Steps -> Constraints -> Review"},
]

FEEDBACK_TAGS = [
    "Needs tighter constraints",
    "Ready for review",
    "Requires domain validation",
    "Template mismatch",
    "Manual edit applied",
    "Insufficient traceability",
]

AUDIT_EVENTS = [
    {"time": "09:42", "actor": "A. Reviewer", "action": "Saved version v1.4.2"},
    {"time": "09:38", "actor": "CAF System", "action": "Reassembled from template TPL-RESEARCH-V3"},
    {"time": "09:33", "actor": "A. Reviewer", "action": "Edited constraints field"},
    {"time": "09:29", "actor": "CAF System", "action": "Validated context object CTX-CAF-0427"},
    {"time": "09:24", "actor": "A. Reviewer", "action": "Created variant VAR-C from VAR-A"},
]
