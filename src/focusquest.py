import math
import time
import argparse
from sessions import save_session, load_sessions
from display import get_terminal_width, print_banner, print_quest_progress, format_duration, print_history
from sfx import play_completion_sound, play_abandon_sound

# Parse command-line arguments for the Focus Quest application.
def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Focus Quest: A gamified command-line focus timer")
    subparsers = parser.add_subparsers(dest="command", required=True)

    start_parser = subparsers.add_parser("start", help="Start a new focus quest")
    history_parser = subparsers.add_parser("history", help="View past focus quests")

    start_parser.add_argument("-d", "--duration", help="The duration of the timer.", type=int, default=25)
    start_parser.add_argument("-n", "--name", help="The name of the quest.", type=str, default="Unnamed Quest")
    start_parser.add_argument("-s", "--silent", help="Run the quest silently without sound effects.", action="store_true")

    history_parser.add_argument("-l", "--limit", help="Limit the number of history entries displayed.", type=int, default=10)

    return parser.parse_args()


# Validate the command-line arguments for the Focus Quest application.
def validate_arguments(args: argparse.Namespace) -> bool:
    if args.command == "start":
        if args.duration <= 0:
            print("Duration must be a positive integer.")
            return False
    elif args.command == "history":
        if args.limit <= 0:
            print("Limit must be a positive integer.")
            return False

    return True


# Run the focus quest timer.
def run_timer(duration: int, name: str, silent: bool = False) -> None:
    width = get_terminal_width()
    start_time = time.monotonic()
    try:
        while True:
            current_time = time.monotonic()
            elapsed_time = current_time - start_time
            remaining_time = max(0, math.ceil(duration - elapsed_time))

            print_quest_progress(name, remaining_time)
            time.sleep(0.1)
            
            if remaining_time == 0:
                break

        print("\n" + "Quest complete!".center(width))

        save_session(name, duration, elapsed_time, True)
    except KeyboardInterrupt:
        print("\n" + "Quest abandoned!".center(width))
        
        save_session(name, duration, elapsed_time, False)
        if not silent:
            play_abandon_sound()
    finally:
        if not silent and remaining_time == 0:
            play_completion_sound()


# Dispatch the command based on the parsed arguments.
def command_dispatcher(args: argparse.Namespace) -> None:
    if args.command == "start":
        print_banner()
        duration = args.duration * 60
        run_timer(duration, args.name, silent=args.silent)
    elif args.command == "history":
        sessions = load_sessions()
        print_history(sessions, args.limit)


# The main entry point for the Focus Quest application.
def main() -> None:
    args = parse_arguments()

    if not validate_arguments(args):
        return

    command_dispatcher(args)


if __name__ == "__main__":
    main()