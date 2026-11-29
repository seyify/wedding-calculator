# 💍 Wedding Cost Calculator

A Streamlit app for planning a wedding budget across multiple currencies.
Enter each expense in whatever currency you paid in, and see everything converted into one currency using live exchange rates.

## Features

- **Multi-currency input** – 12 currencies supported (KRW, USD, EUR, GBP, JPY, CNY, AUD, CAD, SGD, HKD, THB, VND)
- **Live exchange rates** – fetched from ExchangeRate-API and cached for 1 hour, with fallback rates if the request fails
- **Expense categories** – Pre-Wedding and Wedding Day, with preset items you can edit, delete or add to
- **Notes** – add a short note to any expense
- **Budget summary** – total planned, remaining budget, on-track / over-budget status, cost per guest and a progress bar
- **Charts** – donut chart of Pre-Wedding vs Wedding Day spending, plus the top 5 expenses
- **Save & Load** – store a budget under a name and load it later (Supabase)

## Tech Stack

- Python, Streamlit
- Plotly
- Supabase
- ExchangeRate-API

## Getting Started

### 1. Clone and install

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
pip install -r requirements.txt
```

### 2. Set up Supabase

Create a table named `budget` with these columns:

| Column | Type  |
|--------|-------|
| name   | text  |
| data   | jsonb |

### 3. Add your keys

Create `.streamlit/secrets.toml`:

```toml
SUPABASE_URL = "your-supabase-url"
SUPABASE_KEY = "your-supabase-key"
```

> Do not commit this file. Add `.streamlit/secrets.toml` to `.gitignore`.

### 4. Run

```bash
streamlit run wedding_cal.py
```

## How It Works

All amounts are stored internally in KRW and converted to the selected display currency on screen, so switching currencies never changes the underlying numbers.
