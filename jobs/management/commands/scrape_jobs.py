import requests
from django.core.management.base import BaseCommand
from jobs.models import Job
from datetime import datetime

class Command(BaseCommand):
    help = "Scrape jobs from RemoteOK API"

    def handle(self, *args, **kwargs):
        url = "https://remoteok.com/api"
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)
        jobs = response.json()

        # Birinchi element meta bo‘ladi, keyingilar joblar
        for job in jobs[1:]:
            Job.objects.update_or_create(
                url=job.get("url"),
                defaults={
                    "title": job.get("position", ""),
                    "company": job.get("company", ""),
                    "apply_url": job.get("apply_url", ""),
                    "posted_at": datetime.fromtimestamp(job["epoch"])
                }
            )
        self.stdout.write(self.style.SUCCESS("Jobs scraped successfully"))
