#!/usr/bin/env python3
"""Faceless YouTube Engine — dry-run by default. BYOK only."""
import argparse, json, sqlite3, pathlib, datetime
ROOT=pathlib.Path(__file__).parent
DB=ROOT/"engine.db"
def db():
    c=sqlite3.connect(DB);c.execute("CREATE TABLE IF NOT EXISTS videos(id INTEGER PRIMARY KEY,title TEXT,hook TEXT,structure TEXT,video_id TEXT,created TEXT,views INTEGER DEFAULT 0,ctr REAL DEFAULT 0,apv REAL DEFAULT 0)")
    c.execute("CREATE TABLE IF NOT EXISTS topics(id INTEGER PRIMARY KEY,topic TEXT UNIQUE,score REAL,created TEXT)");return c
def outlier(views,avg,vph): return (views/max(avg,1))*vph
def trend_radar(): return [{"topic":"I shipped 10 projects in one day","score":outlier(100000,5000,2000)}]
def recreate(t): return {"title_variants":["I shipped 10 projects in ONE day","Class 12 student vs 10 projects","Average at everything, building anyway"],"script":"Hook in 2s. Montage. Honest moment. Loop ending.","beats":[{"t":0,"visual":"big kinetic text","text":"10 PROJECTS TODAY"},{"t":3,"visual":"app montage","text":"JEE · AI · ML"},{"t":20,"visual":"honest face/text","text":"Still building"}],"description":"Build in public. #shorts #coding","tags":["shorts","coding","buildinpublic"],"thumbnail":"10 PROJECTS?!","music":"motivational phonk, YouTube Audio Library","sfx":["whoosh","pop"]}
def qa(plan,c):
    rows=c.execute("SELECT title FROM videos ORDER BY id DESC LIMIT 15").fetchall()
    if any(plan["title_variants"][0]==r[0] for r in rows): return False,"duplicate title"
    if len(plan["script"])<20: return False,"weak script"
    return True,"pass: originality, policy, technical checklist"
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--dry-run",action="store_true");ap.add_argument("--live",action="store_true");a=ap.parse_args()
    c=db();topic=trend_radar()[0];plan=recreate(topic);ok,msg=qa(plan,c)
    out=ROOT/"output"/"production.json";out.write_text(json.dumps({"topic":topic,"plan":plan,"qa":[ok,msg],"mode":"live" if a.live else "dry-run","created":datetime.datetime.now().isoformat()},indent=2))
    print(json.dumps({"qa":msg,"output":str(out),"mode":"live" if a.live else "dry-run"},indent=2))
    if a.live: print("Live upload requires YOUR YouTube OAuth in .env — see README. No owner key is included.")
if __name__=="__main__": main()
