import json
import os
import time


# Get the file path for storing session data.
def get_session_file_path() -> str:
    return os.path.expanduser("data/sessions.json")


# Load all session data from the storage file.
def load_sessions() -> list[dict]:
    filename = get_session_file_path()
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# Save a new session to the storage file.
def save_session(name: str, duration: int, elapsed_time: int, completed: bool) -> None:
    filename = get_session_file_path()
    os.makedirs(os.path.expanduser(os.path.dirname(filename)), exist_ok=True)
    sessions = load_sessions()
    sessions.append({
        "timestamp": time.time(),
        "name": name,
        "duration": duration,
        "elapsed_time": int(elapsed_time),
        "completed": completed
    })
    with open(filename, "w") as f:
        json.dump(sessions, f, indent=4)