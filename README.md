# Fashion Retail ETL Pipeline

A modular end-to-end ETL (Extract, Transform, Load) pipeline built in Python to scrape product data from [Fashion Studio](https://fashion-studio.dicoding.dev) (a mock fashion retail catalog), clean and standardize the dataset, and load the processed output into multiple storage targets (CSV, Google Sheets, and PostgreSQL). Developed as the final submission for the Belajar Fundamental Pemrosesan Data course under the Coding Camp 2026 — Data Science Cohort (Dicoding Indonesia), achieving a 5/5 review rating.

## Project Structure
```text
├── main.py
├── requirements.txt
├── .env.example
├── utils/
│   ├── extract.py        # Paginated web scraping (up to 50 pages) with error handling
│   ├── transform.py      # Deduplication, regex cleaning, currency conversion, and timestamps
│   └── load.py           # Data loading to PostgreSQL (SQLAlchemy) and Google Sheets API
└── tests/
    ├── test_extract.py   # Unit & mock tests for scraping and network failure handling
    ├── test_transform.py # Unit tests for cleaning & transformation logic
    └── test_load.py      # Unit tests for CSV export validation
```

## Tech Stack
- **Language:** Python 3
- **ETL & Data Processing:** Requests, BeautifulSoup4, Pandas
- **Storage & Integration:** PostgreSQL, SQLAlchemy, Psycopg2, Google Sheets API
- **Testing:** unittest, pytest, coverage

## Setup & Usage
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and configure your credentials (`GSHEET_ID`, `GOOGLE_CREDENTIALS_PATH`, `DB_URL`).
3. Run the ETL pipeline:
   ```bash
   python3 main.py
   ```
4. Run unit tests and check test coverage:
   ```bash
   python3 -m pytest tests
   coverage run -m pytest tests
   ```
