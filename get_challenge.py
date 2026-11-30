import argparse
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

from dotenv import load_dotenv

def read_api_key() -> str:
    load_dotenv()
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise SystemExit("API_KEY is missing or empty in .env")
    return api_key


def fetch_text(url: str) -> str:
    request = Request(url, headers={"Authorization": f"ApiKey {read_api_key()}"}, method="GET")
    try:
        response = urlopen(request)
    except HTTPError as error:
        raise SystemExit(f"Submission failed: HTTP {error.code} {error.reason}") from error

    with response:
        encoding = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(encoding)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("challenge_id")
    challenge_id = parser.parse_args().challenge_id

    output_dir = Path(challenge_id)
    if output_dir.name != challenge_id or output_dir.is_absolute():
        parser.error("challenge_id must be a single folder name")

    encoded_id = quote(challenge_id, safe="")
    for index, resource in enumerate(("input", "statement")):
        url = f"https://kood.mits.ee/api/{resource}/{encoded_id}"
        text = fetch_text(url)
        if index == 0:
            output_dir.mkdir(exist_ok=True)
        (output_dir / f"{resource}.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
