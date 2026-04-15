import logging
import time

logging.basicConfig(
    filename="agent.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

import json
import time


def log_event(event, data):

    log = {
        "event": event,
        "data": data,
        "timestamp": time.time()
    }

    with open("agent.log", "a") as f:

        f.write(
            json.dumps(log) + "\n"
        )

def track_latency(func):
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        latency = round(time.time() - start, 3)

        log_event(
            "latency",
            {
                "function": func.__name__,
                "time": latency
            }
        )

        return result

    return wrapper