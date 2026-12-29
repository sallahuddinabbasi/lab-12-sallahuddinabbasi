# Fake News Detection Dashboard (TruthGuard)

**Student Name:** Sallah-Ud-din Abbasi  
**MSID:** 49441  
**Subject:** Programming for AI  
**Institution:** Federal Urdu University of Arts, Science and Technology, Islamabad  
**Labs Included:** Lab #09 (Streamlit Prototype) + Lab #12 (Full Pandas EDA)

## Project Structure
```text
fake_news_detection/
├── app.py                          # Home & authentication (SQLite + bcrypt)
├── pages/
│   ├── 1_Dashboard.py              # Analytics powered by real WELFake EDA stats
│   ├── 2_Predict.py                # Heuristic article analyzer (Lab 9)
│   └── 3_About.py                  # Project dossier & pipeline status
├── utils/
│   ├── auth.py
│   ├── db.py
│   └── style.py
├── Lab12_Fake_News_EDA.ipynb       # Complete Pandas EDA Jupyter Notebook (Lab 12)
├── Lab12_Fake_News_EDA_Report.pdf  # Submission report matching Lab #09 format
├── eda/
│   ├── cleaned_welfake_news.csv    # Cleaned & enriched dataset (63,108 x 16)
│   ├── welfake_eda_summary.json    # Precomputed EDA metrics for Dashboard
│   ├── sample_articles.csv         # Curated real sample rows for Dashboard
│   └── figures/                    # Exported Matplotlib/Seaborn PNG charts
├── config.toml
├── requirement.txt
└── .env.example
```

## Dataset
**WELFake News Dataset** (`72,134` raw articles → **`63,108`** cleaned & deduplicated unique articles):
- **Real (`0`):** `34,789` (`55.13%`)
- **Fake (`1`):** `28,319` (`44.87%`)
- **Removed during Pandas cleaning:** `783` null/blank-text rows + `8,243` duplicate articles (discovered after dropping `Unnamed: 0`). Missing titles (`518` remaining, all Fake) were filled with `'unknown'`.

## Installation & Setup
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirement.txt
```

## Running the Streamlit App
```bash
streamlit run app.py
```

## Opening / Re-running the Pandas EDA Notebook
```bash
jupyter notebook Lab12_Fake_News_EDA.ipynb
```
The notebook reads local `WELFake_Dataset.csv` if present, or automatically downloads it from HuggingFace when run in Google Colab.
