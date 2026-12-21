import os
import math
import time
import argparse
import winsound
import json


def print_welcome_banner() -> None:
    print("Welcome to Focus Quest!")


def print_quest_status(name: str, minutes: int, seconds: int) -> None:
    print(f"{name} - Time remaining: {minutes:02d}:{seconds:02d}", end="\r", flush=True)


def play_completion_sound() -> None:
    winsound.Beep(523, 150)
    winsound.Beep(659, 150)
    winsound.Beep(784, 150)
    winsound.Beep(1047, 400)
    time.sleep(1)
    winsound.Beep(1047, 400)
    winsound.Beep(784, 150)
    winsound.Beep(659, 150)
    winsound.Beep(523, 150)


def save_session(name: str, duration: int, elapsed_time: float, completed: bool, filename: str = "~/data/sessions.json") -> None:
    session = {
        "timestamp": time.time(),
        "name": name,
        "duration": duration,
        "elapsed_time": elapsed_time,
        "completed": completed
    }

    try:
        os.makedirs(os.path.expanduser(os.path.dirname(filename)), exist_ok=True)

        with open(os.path.expanduser(filename), "r") as f:
            sessions = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        sessions = []

    sessions.append(session)

    with open(os.path.expanduser(filename), "w") as f:
        json.dump(sessions, f, indent=4)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Focus Quest: A gamified command-line focus timer")
    subparsers = parser.add_subparsers(dest="command", required=True)

    start_parser = subparsers.add_parser("start", help="Start a new focus quest")
    history_parser = subparsers.add_parser("history", help="View past focus quests")

    start_parser.add_argument("-d", "--duration", help="The duration of the timer.", type=int, default=25)
    start_parser.add_argument("-n", "--name", help="The name of the quest.", type=str, default="Unnamed Quest")

    return parser.parse_args()


def validate_arguments(args: argparse.Namespace) -> bool:
    if args.command == "start":
        if args.duration <= 0:
            print("Duration must be a positive integer.")
            return False
    elif args.command == "history":
        pass

    return True


def run_timer(duration: int, name: str) -> None:
    start_time = time.monotonic()
    try:
        while True:
            current_time = time.monotonic()
            elapsed_time = current_time - start_time
            remaining_time = max(0, math.ceil(duration - elapsed_time))

            minutes, seconds = divmod(remaining_time, 60)
            print_quest_status(name, minutes, seconds)
            time.sleep(0.1)
            
            if remaining_time == 0:
                break

        print("\nQuest complete!")

        save_session(name, duration, elapsed_time, True)
        play_completion_sound()
    except KeyboardInterrupt:
        print("\nQuest abandoned!")
        
        save_session(name, duration, elapsed_time, False)


def command_dispatcher(args: argparse.Namespace) -> None:
    if args.command == "start":
        duration = args.duration * 60
        run_timer(duration, args.name)
    elif args.command == "history":
        try:
            with open(os.path.expanduser("~/data/sessions.json"), "r") as f:
                sessions = json.load(f)
                for session in sessions:
                    timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(session["timestamp"]))
                    name = session["name"]
                    duration = session["duration"]
                    elapsed_time = session["elapsed_time"]
                    completed = "Yes" if session["completed"] else "No"
                    print(f"{timestamp} - {name} - Duration: {duration} - Elapsed: {elapsed_time} - Completed: {completed}")
        except (FileNotFoundError, json.JSONDecodeError):
            print("No session history found.")


def main() -> None:
    print_welcome_banner()

    args = parse_arguments()

    if not validate_arguments(args):
        return

    command_dispatcher(args)


if __name__ == "__main__":
    main()