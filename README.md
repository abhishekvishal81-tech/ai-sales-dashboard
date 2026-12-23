# AI Sales Dashboard

A lightweight **Python and Streamlit lead-scoring prototype** for sales and business analytics, with CSV-backed reporting that can be opened in Excel.

## What it demonstrates

- Capture lead information: customer name, product interest, budget and urgency.
- Apply transparent scoring rules to classify opportunities as Hot, Warm or Cold.
- Save submitted records to a local CSV.
- Explore lead distribution using a simple dashboard bar chart.

The scoring is deterministic and rule-based, not a trained AI model.

## Scoring rules

| Factor | Points |
| --- | ---: |
| Budget above 50,000 | 30 |
| Budget above 20,000 and up to 50,000 | 20 |
| High urgency | 40 |
| Medium urgency | 20 |
| Product interest provided | 20 |

A score of 80 or higher is Hot; a score of 50–79 is Warm; scores below 50 are Cold.

## Try it locally using fictional records

Install Python, then create a clean demo folder and copy only `app.py` into that folder. From that folder, install the dependencies and initialise a synthetic CSV with the expected column headers before submitting any records:

```bash
python -m pip install streamlit pandas
python -c "import csv; csv.writer(open('data.csv','x',newline='')).writerow(['Time','Name','Product','Budget','Urgency','Score','Status'])"
python -m streamlit run app.py
```

The CSV command refuses to overwrite an existing file. The historical CSV already tracked in this repository lacks headers; using it directly may prevent the existing dashboard chart from rendering as expected. Keep the original file unchanged and use a new local demo file.

## Repository structure

- [app.py](app.py) — input form, scoring, CSV persistence and reporting
- `data.csv` — historical example output, not a production dataset

## Status and data handling

This project is an early prototype and has no production CRM, machine-learning model, or verified live integrations. Use fictitious customer information in demonstrations. Do not commit real customer records, billing data or credentials.

**Potential next steps:** input validation, separate storage from application code, reliable CSV initialisation, unit tests and live CRM integration.
