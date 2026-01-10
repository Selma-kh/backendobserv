import logging
import json
import requests
import os
from datetime import datetime


# 👇 Get env variables directly to avoid import cycles
LOKI_URL = os.environ.get("LOKI_URL", "")
APP_NAME = os.environ.get("APP_NAME", "app")
ENVIRONMENT = os.environ.get("ENVIRONMENT", "DEV")
SEND_LOGS_TO_LOKI = os.environ.get("SEND_LOGS_TO_LOKI", "0")

# 👇 Custom logging handler that sends logs to Loki
class LokiHandler(logging.Handler):
    def __init__(self, labels: dict):
        super().__init__()
        self.labels = labels

    def emit(self, record):
        log_entry = self.format(record)
        payload = {
            "streams": [
                {
                    "labels": self._format_labels(),
                    "entries": [
                        {
                            "ts": datetime.utcnow().isoformat("T") + "Z",
                            "line": log_entry,
                        }
                    ],
                }
            ]
        }
        try:
            requests.post(LOKI_URL, json=payload, timeout=5)
        except Exception as e:
            print("Failed to send log to Loki:", e)

    def _format_labels(self):
        return "{" + ",".join(f'{k}="{v}"' for k, v in self.labels.items()) + "}"


# 👇 JSON log formatter
class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "name": record.name,
            "level": record.levelname,
            "message": record.getMessage(),
            "time": self.formatTime(record, self.datefmt),
        })


# 👇 Function to get the logger
def get_logger(name=APP_NAME):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if SEND_LOGS_TO_LOKI == "1":
        # Loki Handler
        loki_handler = LokiHandler(labels={"app": APP_NAME, "env": "dev"})
        loki_handler.setFormatter(JsonFormatter())
        logger.addHandler(loki_handler)

    if(ENVIRONMENT == "DEV"):
        # Console output
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(JsonFormatter())
        logger.addHandler(console_handler)

    return logger
