# MATRA AI — Autonomous Dropshipping Agent Team (0.2.1)

Backend-only Python/LangGraph project. No website or mobile app.

## Agent teams
- Command & Orchestration
- Dropshipping Product Research
- Meta Ads Intelligence (read-only analysis and campaign drafts)
- Sales & Conversion Optimization
- Supplier & Sourcing Research
- Creative Strategy
- Store/CRO Analysis
- Customer Support Drafting
- Order/Fulfilment Monitoring design
- Finance & Margin Analysis
- Risk, Fraud & Compliance
- Business Intelligence

Each department has specialist role definitions in `matra/registry.py`.

## 24/7 operating model
Run `matra-worker` to start a continuous polling worker. It checks the local task queue and executes queued research/analysis jobs. Termux can be stopped by Android battery management, device shutdown, network loss, or process termination. Reliable always-on operation requires an always-on server/cloud worker.

## Setup in Android Termux

```bash
pkg update -y
pkg install python git -y
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e .
cp .env.example .env
nano .env
```

Add your own authorized AI provider key to `.env`. Never commit `.env` or share API keys.

## Use

```bash
matra status
matra run --department product_research "Research home organization product opportunities in India"
matra enqueue --department meta_ads "Review these campaign metrics: spend=..., clicks=..., purchases=..."
matra-worker
```

Jobs are stored in SQLite. Use `matra jobs` to inspect recent runs.

## Integrations not connected yet
Meta Marketing API, Shopify, supplier platforms, payment gateways, shipping providers, email and analytics are not connected. Connect only official APIs with authorized account access. Missing data or credentials produce a blocked status, never fabricated metrics.

## Autonomy and safety
The worker can continuously perform read-only research, summarize supplied/connected data, draft ad copy, suggest tests, estimate margins from supplied costs, and prepare customer-response drafts. It cannot spend ad budget, publish campaigns, purchase inventory, place orders, alter prices, issue refunds, or send customer messages. External business actions require appropriate authorization and oversight. No sales outcome is guaranteed.
