import os

HOST        = os.environ.get("API_HOST",     "localhost")
PORT        = int(os.environ.get("API_PORT", 8000))
LOG_LEVEL   = os.environ.get("LOG_LEVEL",    "INFO").upper()
CORS_ORIGIN = os.environ.get("CORS_ORIGIN",  "*")
LOG_FILE    = os.environ.get("LOG_FILE",     "app.log")
