import os
import math
import time
import argparse
import winsound
import json


def print_welcome_banner():
    print("Welcome to Focus Quest!")


def print_quest_status(name, minutes, seconds):
    print(f"{name} - Time remaining: {minutes:02d}:{seconds:02d}", end="\r", flush=True)


def play_completion_sound():
    winsound.Beep(523, 150)
    winsound.Beep(659, 150)
    winsound.Beep(784, 150)
    winsound.Beep(1047, 400)
    time.sleep(1)
    winsound.Beep(1047, 400)
    winsound.Beep(784, 150)
    winsound.Beep(659, 150)
    winsound.Beep(523, 150)


def save_session(name, duration, completed, filename="data/sessions.json"):
    session = {
        "timestamp": time.time(),
        "name": name,
        "duration": duration,
        "completed": completed
    }

    try:
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, "r") as f:
            sessions = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        sessions = []

    sessions.append(session)

    with open(filename, "w") as f:
        json.dump(sessions, f, indent=4)


def main():
    print_welcome_banner()

    parser = argparse.ArgumentParser(description="Focus Quest: A gamified command-line focus timer")
    
    parser.add_argument("-d", "--duration", help="The duration of the timer.", type=int, default=25)
    parser.add_argument("-n", "--name", help="The name of the quest.", type=str, default="Unnamed Quest")

    args = parser.parse_args()

    if args.duration <= 0:
        parser.error("Duration must be a positive integer.")

    duration = args.duration * 60
    start_time = time.monotonic()

    try:
        while True:
            current_time = time.monotonic()
            elapsed_time = current_time - start_time

            remaining_time = max(0, math.ceil(duration - elapsed_time))
            minutes, seconds = divmod(remaining_time, 60)

            if remaining_time == 0:
                break

            print_quest_status(args.name, minutes, seconds)

            time.sleep(0.1)

        print("\nQuest complete!")
        play_completion_sound()
        save_session(args.name, duration, True)
    except KeyboardInterrupt:
        print("\nQuest abandoned!")
        save_session(args.name, duration, False)


if __name__ == "__main__":
    main()