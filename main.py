import os
from dotenv import load_dotenv
from utils.cli.cli_parser import CLIParser
import sys
from utils.processing.data_pipeline import process_students_and_rooms_data


def main():
    cli_parser = CLIParser()
    try:
        args = cli_parser.parse_args()
    except SystemExit as e:
        if e.code != 0:
            print(f"Error parsing command line arguments: {e}", file=sys.stderr)
        sys.exit(e.code)

    process_students_and_rooms_data(
        rooms_file=args.rooms_file,
        students_file=args.students_file,
        output_format=args.output_format,
        output_file=args.output_file,
    )


if __name__ == "__main__":
    main()
