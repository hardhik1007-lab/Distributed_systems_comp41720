# Distributed Systems Lab 2 — MongoDB + Python (Replica Set, Consistency)

## Quickstart

```bash
# 1) Start 3-node replica set
docker compose up -d

# 2) Verify rs status
docker logs init-rs

# 3) Install Python deps
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 4) Seed sample data
python seed.py

# 5) Strong consistency experiment
python strong_consistency_demo.py

# 6) Eventual consistency experiment
python eventual_consistency_demo.py

# 7) Failover (leader-follower) experiment
python failover_demo.py
```
Capture the printed outputs and any `mongosh` status snippets as screenshots for the report.