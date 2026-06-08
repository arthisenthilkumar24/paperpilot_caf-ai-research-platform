# PaperPilot_CAF

PaperPilot_CAF is an internal engineering platform for deterministic instruction assembly. It collects structured inputs, validates them, normalizes context objects, assembles static-template instructions, tracks immutable versions, manages structural variants, captures feedback signals, and stores audit trails.

PaperPilot_CAF is not an AI system, chatbot, autonomous workflow engine, optimizer, or ranking system. Same input plus same template produces the same output.

## Architecture

The project is split into configuration, persistence, deterministic engines, services, UI, storage exports, and tests.

```text
paperpilot_caf/
  app.py
  config/              JSON questions, templates, local settings
  database/            SQLAlchemy engine, ORM models, Pydantic schemas, seed
  engines/             Pure deterministic workflow components
  services/            Streamlit-friendly JSON-compatible service methods
  storage/             Local JSON mirrors for contexts, instructions, variants, feedback
  ui/                  Streamlit pages
  utils/               Logging, timestamps, diffing, helpers
  tests/               Unit tests for core deterministic behavior
```

## Workflow

```text
User Input
Question Engine
Validation Layer
Context Builder
Instruction Assembly
Version Creation
Variant Management
Feedback Capture
Iteration Tracking
Audit Storage
```

All actions are user-initiated and auditable. Feedback is stored as a signal only; it does not influence future behavior.

## Backend Modules

- `engines/question_engine.py` loads dynamic questions from `config/questions.json`, supports categories, required flags, options, and conditional visibility.
- `engines/validation_engine.py` validates required fields, input types, and allowed values without inferring or correcting answers.
- `engines/context_builder.py` builds normalized context objects from user-provided values only.
- `engines/instruction_assembler.py` performs literal placeholder replacement against static templates in `config/templates.json`.
- `engines/version_controller.py` provides diffs and literal rollback content.
- `engines/variant_manager.py` creates structure-only variants without ranking or quality comparison.
- `engines/feedback_engine.py` validates human feedback payloads.
- `engines/iteration_controller.py` creates explicit parent-child iteration links.

## Database

SQLite is used locally through SQLAlchemy ORM. The database file is created at:

```text
paperpilot_caf.sqlite3
```

Tables:

- `questions`
- `contexts`
- `instructions`
- `versions`
- `variants`
- `feedback`
- `iteration_links`
- `audit_logs`

Foreign keys are enabled for SQLite. Version records are append-only by architecture: rollback creates a new version rather than mutating old rows.

## Service API

Services return JSON-compatible dictionaries:

- `ContextService.validate_answers(answers)`
- `ContextService.create_context(answers)`
- `InstructionService.assemble_instruction(context_id)`
- `InstructionService.create_version(instruction_id, content, change_description)`
- `InstructionService.rollback_version(version_id)`
- `VariantService.create_variant(context_id, instruction_id, name, structure)`
- `FeedbackService.capture_feedback(payload)`
- `AuditService.get_iteration_history(artifact_id)`

## Installation

```powershell
pip install -r requirements.txt
```

## Database Setup

The Streamlit app initializes tables and seeds configured questions on startup. You can also run the seed script directly:

```powershell
python -m database.seed
```

## Run Streamlit

```powershell
streamlit run app.py
```

Then open:

```text
http://localhost:8501
```

## Example Workflow

1. Enter structured answers in the Question Engine.
2. Validate required fields and allowed values.
3. Build a context object from the provided answers.
4. Assemble an instruction from a static template.
5. Save an immutable version.
6. Create structural variants by changing section order.
7. Capture human feedback and workflow telemetry.
8. Review audit logs and iteration history.

## Deterministic Boundaries

PaperPilot_CAF does not call external APIs, does not use LLMs, does not use machine learning, does not infer missing values, does not rank variants, and does not optimize outputs. It runs locally and offline after dependencies are installed.

## Tests

```powershell
python -m pytest -q
```
