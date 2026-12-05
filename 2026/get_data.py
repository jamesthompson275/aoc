from pathlib import Path

import requests

_HERE = Path(__file__).parent


def get_input_data(day):
    file_path = _HERE.joinpath("Data", f"D{day:02}.txt")
    if not file_path.exists():
        year = _HERE.name
        url = f"https://adventofcode.com/{year}/day/{day}/input"
        token_path = _HERE.joinpath("token.txt")
        if not token_path.exists():
            token_path.touch()
        token = token_path.read_text().strip()
        if not token:
            raise ValueError(
                f"{token_path.resolve()} needs your session token from AoC"
            )
        cookies = {"session": token}
        response = requests.get(url, cookies=cookies, timeout=10)
        response.raise_for_status()
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(response.text)
    raw_data = file_path.read_text().splitlines()
    return raw_data
