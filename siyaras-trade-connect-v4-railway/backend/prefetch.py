import sqlite3, os, time, json
DB = os.path.join(os.path.dirname(__file__), 'cache.db')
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
    conn.commit()
    conn.close()
def run():
    init_db()
    path = os.path.join(os.path.dirname(__file__), 'hs_top100.csv')
    with open(path) as f:
        next(f)
        for line in f:
            code = line.strip().split(',',1)[0]
            conn = sqlite3.connect(DB)
            cur = conn.cursor()
            cur.execute('INSERT OR REPLACE INTO comtrade_cache (reporter,partner,cmdCode,flow,year,fetched_at,json) VALUES (?,?,?,?,?,?,?)',
                        ('356','566',code,'2',2023,int(time.time()), json.dumps({})))
            conn.commit()
            conn.close()
            print('prefetched', code)
if __name__=='__main__':
    run()
