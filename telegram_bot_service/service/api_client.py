import requests
from telegram_bot_service.config import API_BASE_URL


def get_jobs():
    try:
        response = requests.get(API_BASE_URL)
        print("API javobi:", response.text)  # 👈 Shu qo‘shib ko‘r
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Xatolik: {e}")
        return []



def get_job_detail(job_id):
    try:
        url = f"{API_BASE_URL}{job_id}/"   # 👈 bitta ishni olish
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Xatolik: {e}")
        return None
