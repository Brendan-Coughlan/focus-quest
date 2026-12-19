import time
import argparse


def main():
    parser = argparse.ArgumentParser(description="Focus Quest: A gamified command-line focus timer")
    parser.add_argument("--duration", help="The duration of the timer.", type=int)

    args = parser.parse_args()

    start_time = time.monotonic()
    while time.monotonic() - start_time < args.duration:
        print(f"{int(time.monotonic() - start_time)}/{args.duration}", end="\r")


if __name__ == "__main__":
    main()