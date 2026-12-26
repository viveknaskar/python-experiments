# Shortens and expands URLs, stored in a JSON file
#
# python url_shortener.py shorten https://example.com
# python url_shortener.py expand <code>

import argparse
import json
import secrets
import string

MAPPING_FILE = "url_mapping.json"
CODE_CHARACTERS = string.ascii_letters + string.digits
CODE_LENGTH = 7


# Load the URL mapping (original URL -> code) from the JSON file
def load_url_mapping():
    try:
        with open(MAPPING_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}  # nothing has been shortened yet


# Save the URL mapping to the JSON file
def save_url_mapping(url_mapping):
    with open(MAPPING_FILE, "w", encoding="utf-8") as f:
        json.dump(url_mapping, f, indent=2)


# Generate a random code that is not in use yet
def generate_short_url(used_codes=()):
    while True:
        code = "".join(secrets.choice(CODE_CHARACTERS) for _ in range(CODE_LENGTH))
        if code not in used_codes:
            return code


# Shorten a URL. The same URL always gets the same code.
def shorten_url(original_url):
    url_mapping = load_url_mapping()

    if original_url not in url_mapping:
        url_mapping[original_url] = generate_short_url(url_mapping.values())
        save_url_mapping(url_mapping)

    return url_mapping[original_url]


# Expand a code. Returns None if the code is unknown.
def expand_url(short_url):
    for original_url, code in load_url_mapping().items():
        if code == short_url:
            return original_url

    return None


def main():
    parser = argparse.ArgumentParser(description="Shorten and expand URLs.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("shorten", help="get a short code for a URL").add_argument("url")
    commands.add_parser("expand", help="get the URL for a short code").add_argument("code")
    args = parser.parse_args()

    if args.command == "shorten":
        print(shorten_url(args.url))
    else:
        url = expand_url(args.code)
        if url is None:
            parser.exit(1, f"Unknown code: {args.code}\n")
        print(url)


if __name__ == "__main__":
    main()
