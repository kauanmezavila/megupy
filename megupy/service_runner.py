import argparse
from pathlib import Path

from .job import run_scheduler


def main():
    parser = argparse.ArgumentParser(description="Internal MeguPy service runner")
    parser.add_argument(
        "--config", "-c", required=True, type=Path, help="Path to the jobs JSON file"
    )
    args = parser.parse_args()
    run_scheduler(args.config.expanduser().resolve())


if __name__ == "__main__":
    main()
