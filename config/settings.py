from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = BASE_DIR / "config"
STORAGE_DIR = BASE_DIR / "storage"
DATABASE_PATH = BASE_DIR / "paperpilot_caf.sqlite3"
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

QUESTIONS_PATH = CONFIG_DIR / "questions.json"
TEMPLATES_PATH = CONFIG_DIR / "templates.json"

CONTEXT_STORAGE = STORAGE_DIR / "contexts"
INSTRUCTION_STORAGE = STORAGE_DIR / "instructions"
VARIANT_STORAGE = STORAGE_DIR / "variants"
FEEDBACK_STORAGE = STORAGE_DIR / "feedback"
PROMPT_TEMPLATE_STORAGE = STORAGE_DIR / "prompt_templates"

SYSTEM_ACTOR = "CAF System"
