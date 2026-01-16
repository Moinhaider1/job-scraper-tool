from scraper import JobScraper
from database import JobDatabase

#Runs the entire workflow
#Shows progress messages
#Displays results in terminal
#Handles errors gracefully

def main():
    print("=" * 50)
    print("JOB SCRAPER TOOL")
    print("=" * 50)
    print()

    # Initialize database
    print("1. Setting up database...")
    db = JobDatabase()
    print()

    # Initialize scraper
    print("2. Starting scraper...")
    scraper = JobScraper()
    print()

    # Scrape jobs
    print("3. Scraping job listings...")
    jobs = scraper.scrape()
    print()

    # Save to database
    if jobs:
        print("4. Saving jobs to database...")
        saved_count = 0

        for job in jobs:
            try:
                db.save_job(
                    title=job['title'],
                    company=job['company'],
                    location=job['location'],
                    url=job['url']
                )
                saved_count += 1
                print(f"  ✓ Saved: {job['title']} at {job['company']}")
            except Exception as e:
                print(f"  ✗ Failed to save job: {e}")

        print()
        print(f"✓ Successfully saved {saved_count} jobs")
        print()

        # Show statistics
        total_jobs = db.count_jobs()
        print("=" * 50)
        print("DATABASE STATS")
        print("=" * 50)
        print(f"Total jobs in database: {total_jobs}")
        print()

        # Show recent jobs
        print("RECENT JOBS:")
        print("-" * 50)
        recent_jobs = db.get_all_jobs()[:5]  # Show last 5

        for job in recent_jobs:
            print(f"\n[{job[0]}] {job[1]}")
            print(f"    Company: {job[2]}")
            print(f"    Location: {job[3]}")
            print(f"    URL: {job[4]}")
    else:
        print("✗ No jobs scraped")

    print()
    print("=" * 50)
    print("SCRAPING COMPLETE")
    print("=" * 50)

if __name__ == "__main__":
    main()