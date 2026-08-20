# GroundedAI Deployment

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e '.[dev]'
GROUNDEDAI_DB=/var/lib/grounded-ai/index.db GROUNDEDAI_MODE=LOCAL \
 uvicorn app.api:app --host 127.0.0.1 --port 8004
```

Or run `docker compose up --build -d`. The reference binds on loopback and uses a non-root, read-only container with a data volume. Add TLS, authentication, authorization, quotas, and per-tenant storage before remote or multi-user use.

Back up SQLite with its online backup API or stop writers. A restore test must verify document hashes, chunk counts, a known ranked query, a refusal case, and evaluation metrics. External-provider adapters require separate secrets, egress restrictions, retry/cost controls, and data-processing review.
