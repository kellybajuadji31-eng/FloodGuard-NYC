# FloodGuard NYC

A Flask website that looks up historical flood evidence (verified storm flooding, NFIP insurance claims and 311 flooding reports) for any NYC ZIP code, street address or neighborhood, with an optional Gemini assistant that explains the results.

## Run it

Requires Python 3.10 or newer.

In a terminal, from the project folder: 
```
pip install -r requirements_llm.txt
python 04_LLM.py
```

Or in a Jupyter notebook cell opened in the project folder:

```
!pip install -r requirements_llm.txt
!python 04_LLM.py
```

Then open **http://127.0.0.1:5001** and try `10025`, `Upper West Side`, or `120 Broadway`.

No database setup is needed: the app reads `floodguard_mart.db`, a snapshot of the final PostgreSQL mart table, included in this repository.

## Optional: turn on the Gemini assistant

Natural-language questions (e.g. "Have there been verified storms in Astoria?") and the AI explanations need a Google Gemini API key, which is not included in this repository.

1. Copy `.env.example` and rename the copy to `.env`.
2. Replace `YOUR_GOOGLE_AI_STUDIO_KEY` with a key from Google AI Studio.
3. Restart `python 03_app.py`.

Without a key, ZIP, address and neighborhood searches still work and show the database records.

`http://127.0.0.1:5001/api/health` shows how many ZIP codes are loaded, which database is in use, and whether a Gemini key is configured.

## How the data was built

The full project write-up (data sources, tier definitions, key findings and limitations) is in **`FloodGuard_README.ipynb`**.

| File | What it does |
|---|---|
| `01_ingest_mongodb.ipynb` | Loads raw FEMA NFIP claims and NYC 311 flooding reports into MongoDB Atlas |
| `02_transform_postgres.ipynb` | Transforms the raw data into the ZIP-level table `mart_neighborhood_flood_risk` in PostgreSQL |
| `make_snapshot.py` | Copies that table into `floodguard_mart.db` so the app runs anywhere |
| `03_app.py` | Flask app: parameterized SQL lookups, NYC GeoSearch for addresses, Gemini for question parsing and explanations |
| `03_app_flask_f.ipynb` | Notebook version of the app (ZIP and address lookup, without Gemini); reads PostgreSQL |
| `templates/index.html` | The web page |

Re-running notebooks 01 and 02 requires MongoDB Atlas and PostgreSQL connection strings in `.env` and the OpenFEMA claims file `NfipClaimsV3.csv` (download the CSV from https://www.fema.gov/openfema-data-page/nfip-redacted-claims-v3 and save it in the project folder), which is not included because of its size.

No API keys or database passwords are stored in this repository.
