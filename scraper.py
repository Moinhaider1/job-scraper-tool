# main scraping logic using RemoteOK JSON API
import requests
import time

class JobScraper:
    def __init__(self):
        """Initialize the scraper"""
        # RemoteOK public JSON API for dev jobs
        self.json_url = "https://remoteok.com/api"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

    def fetch_page(self):
        """Fetch the job listings JSON"""
        try:
            print(f"Fetching jobs from {self.json_url}...")
            response = requests.get(self.json_url, headers=self.headers)
            response.raise_for_status()
            print("✓ JSON fetched successfully")
            return response.json()  # return as Python list/dict
        except requests.RequestException as e:
            print(f"✗ Error fetching JSON: {e}")
            return None

    def parse_jobs(self, data):
        """Extract job data from JSON"""
        jobs = []

        if not data or len(data) < 2:
            print("✗ No job data found in JSON")
            return jobs

        # first element is metadata, skip it
        for element in data[1:11]:  # first 10 jobs
            try:
                title = element.get('position', 'N/A')
                company = element.get('company', 'N/A')
                location = element.get('location', 'Remote')
                url = "https://remoteok.com" + element.get('url', '')

                job = {
                    'title': title,
                    'company': company,
                    'location': location,
                    'url': url
                }
                jobs.append(job)
            except Exception:
                continue

        print(f"Found {len(jobs)} job listings")
        return jobs

    def scrape(self):
        """Main scraping function"""
        data = self.fetch_page()
        if data:
            jobs = self.parse_jobs(data)
            print(f"✓ Successfully scraped {len(jobs)} jobs")
            return jobs
        else:
            print("✗ Scraping failed")
            return []
