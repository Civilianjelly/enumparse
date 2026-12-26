import re
import argparse
import sys

# \b is to catch any "VALID" matching inside a longer word (eg. "INVALID")
kerbrute_pattern = r"\bVALID USERNAME:\s+([\w.-]+)@"


def get_text(file_path: str) -> str:
    with open(file_path, "r") as file:
        return file.read()


def extract_kerbrute(text) -> list[str]:
    parsed_text = re.findall(kerbrute_pattern, text)
    return parsed_text


def normalise(usernames) -> list[str]:
    lowercase_text = [word.lower() for word in usernames]
    dedupped = list(dict.fromkeys(lowercase_text))
    return dedupped


def newline_format(list_usernames) -> str:
    formatted_names = "\n".join(list_usernames)
    return formatted_names


def main():
    parser = argparse.ArgumentParser(
        prog="enumparse",
        description="Tool for parsing kerbrute output"
    )
    parser.add_argument("-f", "--file_path", help="path to kerbrute log", required=True)
    parser.add_argument("-o", "--output", help="Writes usernames to file instead of stdout")
    args = parser.parse_args()
    try:
        raw_text = get_text(args.file_path)
    except FileNotFoundError:
        print(f"{args.file_path} not found", file=sys.stderr)
        sys.exit(1)
    except PermissionError:
        print(f"{args.file_path} Permission denied", file=sys.stderr)
        sys.exit(1)
    extracted = extract_kerbrute(raw_text)
    cleaned = normalise(extracted)
    newline_output = newline_format(cleaned)
    if args.output is not None and args.output != "":
        with open(args.output, "w") as file:
            file.write(newline_output + "\n")
        print(f"{len(cleaned)} usernames written to {args.output}", file=sys.stderr)
    else:
        print(newline_output)


if __name__ == "__main__":
    main()
