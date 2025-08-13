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
        self._add_argument()

    def _add_argument(self):
        self.parser.add_argument(
            "--room_files",
            type=str,
            required=True,
            help="Path to the room files directory.",
        )

        self.parser.add_argument(
            "--student_files",
            type=str,
            required=True,
            help="Path to the student files directory.",
        )
        self.parser.add_argument(
            "--output_format",
            type=str,
            choices=["json", "yaml"],
            help="Output format for the processed data.",
        )
        self.parser.add_argument(
            "--output_file",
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

        if not os.path.isdir(args.room_files):
            raise ValueError(
                f"Room files directory '{args.room_files}' does not exist."
            )
        if not os.path.isdir(args.student_files):
            raise ValueError(
                f"Student files directory '{args.student_files}' does not exist."
            )

        output_ext = os.path.splitext(args.output_file)[1].split(".")
        if output_ext != args.output_format:
            self.parser.error(
                f"Output file extension '{output_ext}' does not match the specified output format '{args.output_format}'."
            )
        return args
