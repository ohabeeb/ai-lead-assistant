import os
import requests


def send_alert(text):
    topic = os.environ["NTFY_TOPIC"]
    requests.post(
        f"https://ntfy.sh/{topic}",
        data=text.encode("utf-8"),
    )


if __name__ == "__main__":
    send_alert("Test alert from your lead assistant")