import shutil
import time
import tabulate


# Get the terminal width.
def get_terminal_width() -> int:
    return shutil.get_terminal_size(fallback=(80, 24)).columns


# Format a timestamp into a human-readable string.
def format_timestamp(timestamp: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(timestamp))


# Format a duration in seconds into a human-readable string.
def format_duration(seconds: int) -> str:
    hours, minutes = divmod(seconds, 3600)
    minutes, seconds = divmod(minutes, 60)
    return (
        f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        if hours > 0
        else f"{minutes:02d}:{seconds:02d}"
    )


# Print the banner for the Focus Quest application.
def print_banner() -> None:
    width = get_terminal_width()

    print("=" * width)
    print("FOCUS QUEST".center(width))
    print("Every minute counts!".center(width))
    print("=" * width)


# Print the progress of the current quest in the terminal.
def print_quest_progress(name: str, duration: int) -> None:
    width = get_terminal_width()

    formatted_duration = format_duration(duration)

    print(f"{name} - {formatted_duration}".center(width), end="\r", flush=True)


# Print a single history entry in the terminal.
def print_history_entry(
    timestamp: str, name: str, duration: int, elapsed_time: int, completed: bool
) -> None:
    width = get_terminal_width()
    
    formatted_timestamp = format_timestamp(timestamp)
    formatted_duration = format_duration(duration)
    formatted_elapsed = format_duration(elapsed_time)

    status = "Completed" if completed else "Abandoned"
    print(
        f"{formatted_timestamp} - {name} - Duration: {formatted_duration} - Elapsed: {formatted_elapsed} - Status: {status}".center(
            width
        )
    )


# Print the history of past focus quests in the terminal.
def print_history(sessions: list[dict], limit: int) -> None:
    if not sessions:
        print("No session history found.")
    else:
        print(
            tabulate.tabulate(
                [
                    (
                        format_timestamp(session["timestamp"]),
                        session["name"],
                        format_duration(session["duration"]),
                        format_duration(session["elapsed_time"]),
                        "Completed" if session["completed"] else "Abandoned",
                    )
                    for session in sessions[:limit]
                ],
                headers=["Timestamp", "Name", "Duration", "Elapsed", "Status"],
            )
        )
