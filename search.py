import pandas as pd

def search_receipts(df, keyword):
    """
    Search receipts by merchant, date, or amount.
    """
    if not keyword:
        return df

    keyword = str(keyword).lower()

    filtered_df = df[
        df["merchant"].str.lower().str.contains(keyword, na=False) |
        df["date"].astype(str).str.contains(keyword, na=False) |
        df["total"].astype(str).str.contains(keyword, na=False)
    ]

    return filtered_df
