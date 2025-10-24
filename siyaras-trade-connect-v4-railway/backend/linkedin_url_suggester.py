import requests, urllib.parse, sqlite3, os, time
from bs4 import BeautifulSoup

DB = os.path.join(os.path.dirname(__file__), 'cache.db')

def cache_linkedin_url(company, url=None):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS linkedin_cache (
                    id INTEGER PRIMARY KEY,
                    company TEXT UNIQUE,
                    linkedin_url TEXT,
                    fetched_at INTEGER
                )""")
    if url:
        cur.execute('INSERT OR REPLACE INTO linkedin_cache (company, linkedin_url, fetched_at) VALUES (?,?,?)', (company, url, int(time.time())))
        conn.commit()
        conn.close()
        return url
    else:
        cur.execute('SELECT linkedin_url FROM linkedin_cache WHERE company=?', (company,))
        row = cur.fetchone()
        conn.close()
        return row[0] if row else None

def suggest_linkedin_url(company_name):
    headers = {'User-Agent':'Mozilla/5.0'}
    query = f'site:linkedin.com/company "{company_name}" Nigeria'
    url = 'https://www.google.com/search?q=' + urllib.parse.quote(query)
    try:
        r = requests.get(url, headers=headers, timeout=10)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')
        for a in soup.find_all('a', href=True):
            href = a['href']
            if 'linkedin.com/company' in href:
                if href.startswith('/url?q='):
                    href = href.split('/url?q=')[1].split('&')[0]
                return href
    except Exception:
        return None
