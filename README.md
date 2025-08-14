# Eastvantage Data Engineer Assignment

## Description
This repository contains my solution to the Eastvantage Data Engineer assignment.  
It includes:
- **SQL solution** using SQLite
- **Pandas solution** using Python

Both approaches filter out:
- Customers whose total purchased quantity is 0
- Items with no purchase

---

## Files
- `data.db` — SQLite database containing all tables
- `solution.py` — Script with both SQL and Pandas implementations
- `output_sql.csv` — Output from SQL query
- `output_pandas.csv` — Output from Pandas processing

---

## How to Run
```bash
pip install -r requirements.txt
python solution.py
```
The results will be saved as:
- `output_sql.csv`
- `output_pandas.csv`
