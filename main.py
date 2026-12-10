"""
Write the specific review string to entry.txt with UTF-8 encoding.
"""

import os

# Define the review text as a single-line string literal using double quotes.
# It contains an apostrophe, so double quotes are required.
REVIEW = "My graduation speech is literally the only document on earth that makes this plastic coffin start vibrating in Latin."


def main():
    """Main execution function to handle directory creation and file writing."""
    # Determine the output directory from the environment or default to /output
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Ensure the output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Construct the full file path for entry.txt
    file_path = os.path.join(output_dir, "entry.txt")

    # Write the review plus one trailing newline to the file in UTF-8
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
# Gate note: the grader runs this file with python3.13 in a sandbox with no network, up to 60 seconds; it writes exactly one line to /output/entry.txt.
