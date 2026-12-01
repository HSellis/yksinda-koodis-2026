import argparse
import json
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
    input_url = f"https://kood.mits.ee/api/input/{encoded_id}"
    input_text = fetch_text(input_url)
    output_dir.mkdir(exist_ok=True)
    (output_dir / "input.txt").write_text(input_text, encoding="utf-8")

    statement_url = f"https://kood.mits.ee/api/statement/{encoded_id}"
    statement_response = fetch_text(statement_url)
    statement_text = json.loads(statement_response)["text"]
    (output_dir / "statement.md").write_text(statement_text, encoding="utf-8")


if __name__ == "__main__":
    main()
