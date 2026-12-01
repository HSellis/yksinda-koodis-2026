import argparse
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from dotenv import load_dotenv


def read_api_key() -> str:
    load_dotenv()
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise SystemExit("API_KEY is missing or empty in .env")
    return api_key


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("challenge_id", type=int)
    challenge_id = parser.parse_args().challenge_id

    challenge_dir = Path(str(challenge_id))
    answer = (challenge_dir / "answer.txt").read_text(encoding="utf-8")
    solution = (challenge_dir / "solution.py").read_text(encoding="utf-8")
    payload = json.dumps(
        {
            "challenge_id": int(challenge_id),
            "answer": answer,
            "solution": solution,
        },
        ensure_ascii=False,
    ).encode("utf-8")
    request = Request(
        "https://kood.mits.ee/api/submit",
        data=payload,
        headers={
            "Authorization": f"ApiKey {read_api_key()}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(request) as response:
            encoding = response.headers.get_content_charset() or "utf-8"
            result = response.read().decode(encoding)
    except HTTPError as error:
        raise SystemExit(f"Submission failed: HTTP {error.code} {error.reason}") from error

    if result:
        print(result)
    else:
        print("Submission successful.")


if __name__ == "__main__":
    main()
