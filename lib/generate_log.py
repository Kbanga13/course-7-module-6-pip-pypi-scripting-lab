import os
from datetime import datetime

import requests


def generate_log(data):
    """Generate a dated log file from a list of text entries."""
    if not isinstance(data, list):
        raise ValueError("Data must be a list of log entries.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w", encoding="utf-8") as output_file:
        for entry in data:
            output_file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_sample_post(post_id=1):
    """Retrieve a sample post from a public API."""
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    try:
        post = fetch_sample_post()
        log_lines = [
            "Sample automation log",
            f"Fetched title: {post.get('title', 'N/A')}",
            f"Post body: {post.get('body', 'N/A')}",
        ]
    except Exception as exc:
        log_lines = [
            "Sample automation log",
            "Unable to fetch remote data.",
            f"Error: {exc}",
        ]

    generate_log(log_lines)
