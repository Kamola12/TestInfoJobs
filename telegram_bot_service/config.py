import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = "8068123314:AAGt6p_J64fnxbvkOYoFYiEy1YtAM0ZbMXE"
API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000/api/jobs/")
PAGE_SIZE=10