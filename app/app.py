from flask import Flask
import logging
import random

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

@app.route("/")
def home():

    logs = [
        ("INFO", "User authenticated"),
        ("INFO", "Payment successful"),
        ("WARNING", "Database connection slow"),
        ("ERROR", "Connection timeout"),
        ("ERROR", "Payment failed"),
        ("INFO", "Retry successful")
    ]

    level, message = random.choice(logs)

    if level == "INFO":
        logging.info(message)
    elif level == "WARNING":
        logging.warning(message)
    else:
        logging.error(message)

    return "Hello from Kubernetes!", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
