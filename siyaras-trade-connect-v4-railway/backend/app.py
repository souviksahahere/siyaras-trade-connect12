import os, json, sqlite3, time
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse, StreamingResponse
import requests

app = FastAPI(title="Siyaras Trade Connect")

DB = "cache.db"

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS comtrade_cache (
                    id INTEGER PRIMARY KEY,
                    reporter TEXT,
                    partner TEXT,
                    cmdCode TEXT,
                    flow TEXT,
                    year INTEGER,
                    fetched_at INTEGER,
                    json TEXT,
                    UNIQUE(reporter,partner,cmdCode,flow,year)
                )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS linkedin_cache (
                    id INTEGER PRIMARY KEY,
                    company TEXT UNIQUE,
                    linkedin_url TEXT,
                    fetched_at INTEGER
                )""")
    conn.commit()
    conn.close()

init_db()

# load HS map
HS_MAP = {}
try:
    with open(os.path.join(os.path.dirname(__file__), 'hs_top100.csv')) as f:
        next(f)
        for line in f:
            if not line.strip(): continue
            code, desc = line.strip().split(',',1)
            HS_MAP[code] = desc
except Exception:
    HS_MAP = {}

@app.get('/api/hslist')
def hs_list():
    return HS_MAP

@app.get('/api/enrich')
def enrich(hs: str = Query(...), linkedin: int = Query(0)):
    # return sample leads from sample_leads.csv if present
    leads = []
    try:
        with open(os.path.join(os.path.dirname(__file__), 'sample_leads.csv')) as f:
            hdr = f.readline().strip().split(',')
            for line in f:
                vals = line.strip().split(',')
                item = {hdr[i]: vals[i] if i < len(vals) else '' for i in range(len(hdr))}
                if item.get('HS','') == hs:
                    leads.append(item)
    except Exception:
        pass

    # optional linkedin suggestions (uses linkedin_url_suggester)
    if linkedin == 1:
        try:
            from linkedin_url_suggester import suggest_linkedin_url, cache_linkedin_url
            for lead in leads:
                name = lead.get('Company','').strip()
                if not name: continue
                cached = cache_linkedin_url(name)
                if cached:
                    lead['linkedin_url'] = cached
                else:
                    url = suggest_linkedin_url(name)
                    if url:
                        cache_linkedin_url(name, url)
                        lead['linkedin_url'] = url
                    else:
                        lead['linkedin_url'] = ''
        except Exception:
            pass

    return leads

if __name__ == '__main__':
    import uvicorn
    port = int(os.environ.get('PORT', 8000))
    uvicorn.run('app:app', host='0.0.0.0', port=port, reload=True)
