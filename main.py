"""One calm line for the 3 A.M. outage status page."""

import os

LINE = (
    "3 A.M. status: production is down, engineers are up, "
    "and coffee has been paged — we're tracing the fault; "
    "next update in 30 minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
