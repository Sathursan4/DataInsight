from pathlib import Path
from uuid import uuid4
import shutil

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SESSION_ROOT = PROJECT_ROOT / "data" / "session_uploads"

def copy_to_session(source_path: str) -> tuple[Path, Path]:
    """Copy the user's CSV into an app-owned session folder; never alter the original."""
    source = Path(source_path).expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError("The selected file could not be found.")
    session_dir = SESSION_ROOT / uuid4().hex
    session_dir.mkdir(parents=True, exist_ok=False)
    destination = session_dir / source.name
    shutil.copy2(source, destination)
    return session_dir, destination

def remove_session(session_dir: Path | None) -> None:
    """Remove only the session folder created by this application."""
    if session_dir is None:
        return
    session_dir = Path(session_dir).resolve()
    root = SESSION_ROOT.resolve()
    if session_dir.parent == root and session_dir.exists():
        shutil.rmtree(session_dir, ignore_errors=True)

def clean_stale_sessions() -> None:
    """Remove leftover app-owned session folders from previous unclean exits."""
    SESSION_ROOT.mkdir(parents=True, exist_ok=True)
    for child in SESSION_ROOT.iterdir():
        if child.is_dir():
            shutil.rmtree(child, ignore_errors=True)
