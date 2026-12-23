# AI Sales Dashboard

**Sales operations | Lead qualification | Business analytics**

A local Streamlit prototype that helps a salesperson prioritize leads and monitor the pipeline. The scoring rules are transparent and deterministic; this is not a trained AI model.

```mermaid
flowchart LR
 A[Lead capture] --> B[Validate]
 B --> C[Score: budget + urgency + interest]
 C --> D[Hot / Warm / Cold]
 D --> E[Local SQLite]
 E --> F[Dashboard & CSV export]
```

## Working features

- Two isolated workspaces: fictional demo records versus local private leads.
- Validated lead entry, transparent scores, automatic Hot/Warm/Cold classification.
- Pipeline dashboard with lead counts, stated budgets, average score, and status chart.
- Filter by status or search for name/product, then download an Excel-readable CSV.
- CSV spreadsheet formula-injection protection for user-entered text.

## Scoring rules

| Factor | Points |
| --- | ---: |
| Budget above INR 50,000 | 30 |
| Budget above INR 20,000 and up to 50,000 | 20 |
| High / medium urgency | 40 / 20 |
| Product interest provided | 20 |

Hot: 80–90; Warm: 50–79; Cold: below 50. Total stated budget is **not** realized revenue.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1
```

Use **Demo workspace** for a demonstration: four fictional leads appear automatically. Select **Private leads** for a separate local database. The original tracked `data.csv` is a historical example; it is preserved but never used by the rebuilt app. New SQLite files are stored under ignored `runtime/`; do not publish them or use real customer details in screenshots.

## Verification

```bash
python -m unittest test_lead_model test_dashboard -v
```

Verified 23 December 2026 using Python 3.12, Streamlit 1.68.0 and pandas 3.1.2 on Windows: three tests passed, including score boundaries, invalid budgets, database isolation, duplicate demo-seed prevention, spreadsheet-safe export, actual Streamlit submission, and empty-form validation. Live browser demo loaded all four fictional records with two Hot leads.

## Project files

- `app.py`: interactive Streamlit dashboard
- `lead_model.py`: scoring, validation, persistence and export
- `test_lead_model.py`, `test_dashboard.py`: automated checks
- `requirements.txt`: runtime dependencies
- `data.csv`: unchanged historical example

**Limitations:** single-device prototype without login, CRM integration, ML scoring or multi-user access controls. Not intended for production customer data. Roadmap: authenticated accounts, CRM webhook mapping and human-reviewed AI assistance.

**Portfolio:** Abhishek Vishal • MBA (AI for Business Strategy) • [GitHub profile](https://github.com/abhishekvishal81-tech)
