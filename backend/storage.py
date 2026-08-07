from pathlib import Path
import json

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
NOTES_FILE = DATA_DIR / "notes.json"
COMPANY_FILE = DATA_DIR / "company.json"
CERTS_FILE = DATA_DIR / "certifications.json"


def load_notes():
    if not NOTES_FILE.exists():
        return [], 1
    try:
        payload = json.loads(NOTES_FILE.read_text())
        notes = payload.get("notes", [])
        next_id = payload.get("next_id", 1)
        if not isinstance(notes, list) or not isinstance(next_id, int):
            return [], 1
        return notes, next_id
    except Exception:
        return [], 1


def save_notes(notes, next_id):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    NOTES_FILE.write_text(json.dumps({"notes": notes, "next_id": next_id}, indent=2))


def load_company():
    if not COMPANY_FILE.exists():
        return {}
    try:
        payload = json.loads(COMPANY_FILE.read_text())
        return payload if isinstance(payload, dict) else {}
    except Exception:
        return {}


def save_company(company):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    COMPANY_FILE.write_text(json.dumps(company, indent=2))


def load_certs():
    if not CERTS_FILE.exists():
        return []
    try:
        payload = json.loads(CERTS_FILE.read_text())
        return payload if isinstance(payload, list) else []
    except Exception:
        return []


def save_certs(certs):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    CERTS_FILE.write_text(json.dumps(certs, indent=2))
