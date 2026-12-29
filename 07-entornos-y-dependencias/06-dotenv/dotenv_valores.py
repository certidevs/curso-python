import os

from dotenv import dotenv_values

os.environ["APP_MODE"] = "produccion"
config = dotenv_values(".env", encoding="utf-8")
print(config.get("LOG_LEVEL"), os.environ["APP_MODE"])
