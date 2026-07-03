# PhonePe Expense Analyzer

Streamlit app jo PhonePe transaction statement (CSV) upload karke category-wise
spending analysis dikhata hai — pandas & numpy use karke.

## Features
- Total spent vs received
- Numpy stats: mean, median, std deviation, 90th percentile
- Category-wise breakdown (pie + bar chart)
- Daily & monthly spending trend
- Category filter

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Data format
CSV columns required: `Date, Description, Type, Amount, Category`
(Use the cleaning script to convert raw PhonePe statement CSV into this format.)
