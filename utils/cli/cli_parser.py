import argparse
import os


class CLIParser:
    """
    CLIParser is responsible for parsing command line arguments
    """

    def __init__(self):
        self.parser = argparse.ArgumentParser(
            description="CLI for managing environment variables."
        )
        self._add_arguments()

    def _add_arguments(self):
        self.parser.add_argument(
            "--rooms-file",
            type=str,
            required=True,
            help="Path to the room files directory.",
        )

        self.parser.add_argument(
            "--students-file",
            type=str,
            required=True,
            help="Path to the student files directory.",
        )
        self.parser.add_argument(
            "--output-format",
            type=str,
            choices=["json", "xml"],
            help="Output format for the processed data.",
        )
        self.parser.add_argument(
            "--output-file",
            type=str,
            required=True,
            help="Path to the output file where the processed data will be saved.",
        )

    def parse_args(self):
        """
        Parses the command line arguments and returns them as a Namespace object.
        :return: Namespace object containing parsed arguments
        """
        args = self.parser.parse_args()

        if not os.path.exists(args.rooms_file):
            self.parser.error(f"Error: Rooms file not found at '{args.rooms_file}'")
        if not os.path.exists(args.students_file):
            self.parser.error(
                f"Error: Students file not found at '{args.students_file}'"
            )

        output_ext = os.path.splitext(args.output_file)[1].lstrip(".")
        if output_ext != args.output_format:
            self.parser.error(
                f"Error: Output file extension '.{output_ext}' does not match the specified output format '{args.output_format}'."
            )

        return args
