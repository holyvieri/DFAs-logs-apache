import argparse

def extract_status(line: str) -> str | None:
    """
    Extract the HTTP status code from a single line of an Apache log
    written in Common Log Format (CLF).

    The function follows the CLF structure, where the HTTP status code
    appears as the second-to-last token in the line:

    host ident user [date] "request" status bytes

    This function performs the following:
    1. Strips whitespace.
    2. Tokenizes the line by whitespace.
    3. Checks if the second-to-last token is a 3-digit numeric code.
    4. Returns the validated status code as a string.

    Parameters
    ----------
    line : str
        A single line from an Apache log file (CLF format).

    Returns
    -------
    str or None
        The 3-digit HTTP status code (e.g., "200", "404"), or None if:
        - the line is malformed,
        - the token is missing,
        - the token is not exactly 3 digits,
        - or it is not numeric.

    Notes
    -----
    - This function does not raise exceptions for invalid lines; it simply
      returns None to allow safe batch processing.
    - Designed for use with processing routines that separate valid and
      invalid log entries (e.g., DFAs in JFLAP).
    """
    line = line.strip()
    if not line:
        return None

    tokens = line.split()

    # In CLF, the HTTP status is always the second-to-last token:
    if len(tokens) < 2:
        return None

    status = tokens[-2]

    # A valid HTTP status must be exactly 3 digits
    if status.isdigit() and len(status) == 3:
        return status

    return None


def process_file(input_file: str):

    """
    Processes an Apache log file (Common Log Format - CLF) and extracts
    valid HTTP status codes, separating them into three different output files.

    This function performs the following steps:
    1. Reads the input log file line by line.
    2. Extracts the official HTTP status code using the `extract_status` function.
       Only 3-digit numeric codes are considered valid (e.g., '200', '404').
    3. Categorizes each extracted status into one of three groups:
         - '200'      → appended to status_200.txt
         - '404'      → appended to status_404.txt
         - any other  → appended to status_other.txt
    4. Writes each category into its own output file, one code per line.
    5. Prints a summary containing the number of statuses extracted for each group
       and the names of the files generated.

    Parameters
    ----------
    input_file : str
        Path to the .txt file containing Apache log lines in Common Log Format.

    Output Files Generated
    ----------------------
    status_200.txt
        Contains all extracted occurrences of HTTP status 200.

    status_404.txt
        Contains all extracted occurrences of HTTP status 404.

    status_other.txt
        Contains all other valid HTTP status codes (e.g., 301, 302, 403, 500, etc.).

    Notes
    -----
    - Lines that do not contain a valid 3-digit HTTP status code are ignored.
    - This preprocessing step is designed to prepare clean input files for DFA
      (Deterministic Finite Automaton) testing in JFLAP.
    - The generated files contain raw symbols only (e.g., "200"), which can be
      directly loaded into JFLAP's Multiple Run interface.
    """
    statuses_200 = []
    statuses_404 = []
    statuses_other = []

    with open(input_file, "r", encoding="utf-8") as file:
        for line in file:
            status = extract_status(line)
            if not status:
                continue  # skip invalid or malformed lines

            if status == "200":
                statuses_200.append(status)
            elif status == "404":
                statuses_404.append(status)
            else:
                statuses_other.append(status)

    # Write the three output files
    with open("status_200.txt", "w", encoding="utf-8") as file:
        for s in statuses_200:
            file.write(s + "\n")

    with open("status_404.txt", "w", encoding="utf-8") as file:
        for s in statuses_404:
            file.write(s + "\n")

    with open("status_other.txt", "w", encoding="utf-8") as file:
        for s in statuses_other:
            file.write(s + "\n")

    # Print summary
    print(f"Input file: {input_file}")
    print("-" * 10)
    print(f"200 statuses extracted:  {len(statuses_200)}")
    print(f"404 statuses extracted:  {len(statuses_404)}")
    print(f"Other statuses extracted: {len(statuses_other)}")
    print("-" * 10)
    print("Files generated:")
    print(" → status_200.txt")
    print(" → status_404.txt")
    print(" → status_other.txt")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Extract and separate HTTP status codes from Apache log files (CLF)."
    )

    parser.add_argument(
        "input_file",
        help="Path to the .txt file containing Apache log lines."
    )

    args = parser.parse_args()

    process_file(args.input_file)
