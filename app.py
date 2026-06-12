from flask import Flask
import logging
import os
from logging.handlers import RotatingFileHandler

app = Flask(__name__)

if not os.path.exists("logs"):
    os.makedirs("logs")

handler = RotatingFileHandler(
    "logs/app.log",
    maxBytes=200,
    backupCount=3
)

formatter = logging.Formatter(
    '%(asctime)s %(levelname)s %(message)s'
)

handler.setFormatter(formatter)

app.logger.addHandler(handler)
app.logger.setLevel(logging.INFO)


@app.route("/")
def home():
    app.logger.info("Home endpoint called")
    return "App Running"


@app.route("/error")
def error():
    try:
        x = 1 / 0
    except Exception as e:
        app.logger.error(f"Error occurred: {str(e)}")
    return "Error triggered"


if __name__ == "__main__":
    app.run(debug=False)
