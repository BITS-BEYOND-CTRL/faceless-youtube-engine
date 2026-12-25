# Faceless YouTube Engine — APEX

> 🌐 **Live website:** not deployed — run locally (see instructions below). Portfolio: [https://bits-beyond-ctrl.github.io/](https://bits-beyond-ctrl.github.io/)
7 modules: Trend Radar (outlier score), Transformative Recreation, Video/Thumbnail Factory, QA Gate, Publisher, Analytics Watchdog (6h/24h/72h/7d, title rescue), Comment Intelligence.
Default config: Build-in-public Shorts, 1/day, sharp honest persona. Forbidden: medical/financial/legal advice personas, staged distress, shock-bait, copied/reuploaded content.
## BYOK
No owner API key included. Put YOUR keys in `.env` (see `.env.example`). Never commit `.env`.
## Run
```bash
cp .env.example .env   # fill YOUR keys
python3 orchestrator.py --dry-run
python3 orchestrator.py --live   # only after YOUR YouTube OAuth setup
```
YouTube OAuth: create a Google Cloud project, enable YouTube Data API v3 + Analytics API, download `client_secrets.json`, run once to authorise. Quota, retries, SQLite dedupe and STRATEGY_MEMORY.json feedback are built into the design.
