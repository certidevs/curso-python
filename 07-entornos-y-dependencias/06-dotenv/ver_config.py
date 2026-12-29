import os

from dotenv import load_dotenv

print("load_dotenv:", load_dotenv())
print("DATABASE_URL:", os.environ.get("DATABASE_URL"))
print("LOG_LEVEL:", os.environ.get("LOG_LEVEL"))
