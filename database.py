#database operations
import sqlite3


class JobDatabase:

  def __init__(self):  #like the C++ constructor
    """Initialize database connection"""
    self.db_name = "jobs.db"
    self.create_table()

  def create_table(self):  #sets up database schema
    """Create jobs table if it doesn't exist"""
    conn = sqlite3.connect(self.db_name)
    cursor = conn.cursor()

    cursor.execute('''
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                company TEXT,
                location TEXT,
                url TEXT,
                scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

    conn.commit()
    conn.close()
    print("✓ Database table ready")

  def save_job(self, title, company, location, url):
    #to insert a new job into the database
    """Save a single job to database"""
    conn = sqlite3.connect(self.db_name)
    cursor = conn.cursor()

    cursor.execute(
        '''
            INSERT INTO jobs (title, company, location, url)
            VALUES (?, ?, ?, ?)
        ''', (title, company, location, url))

    conn.commit()
    conn.close()

  def get_all_jobs(self):  #retrieve data
    """Get all jobs from database"""
    conn = sqlite3.connect(self.db_name)
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM jobs ORDER BY scraped_at DESC')
    jobs = cursor.fetchall()

    conn.close()
    return jobs

  def count_jobs(self):
    """Count total jobs in database"""
    conn = sqlite3.connect(self.db_name)
    cursor = conn.cursor()

    cursor.execute('SELECT COUNT(*) FROM jobs')
    count = cursor.fetchone()[0]

    conn.close()
    return count
