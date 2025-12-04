import pandas as pd
import re

def analyze_market(df):
    if df.empty:
        return {"error": "No data found."}

    # 1. Clean Price
    def clean_price(price_str):
        if isinstance(price_str, str):
            clean_str = re.sub(r'[^\d]', '', price_str)
            if clean_str:
                return int(clean_str)
        return 0

    df['Price'] = df['Price_Str'].apply(clean_price)
    
    # 2. Basic Garbage Filter (Absolute Minimum)
    # Filter out "Call for Price" (0) and extremely low junk (< 5000)
    df = df[df['Price'] > 5000]
    
    if len(df) == 0:
         return {"error": "No valid prices found (all were 0 or junk)."}

    # 3. SMART FILTER: Price Ratio Check
    # This prevents Spare Parts from mixing with Vehicles.
    # Logic: Find the most expensive item. Anything < 5% of that is likely a part.
    max_price_in_batch = df['Price'].max()
    threshold = max_price_in_batch * 0.05 # 5% threshold
    
    # Apply the Smart Filter
    df = df[df['Price'] > threshold]

    if len(df) < 3:
        # If we filtered too aggressively, just return what we have
        clean_df = df
    else:
        # 4. Remove Statistical Outliers (Standard IQ Inter-Quartile Range)
        low_cutoff = df['Price'].quantile(0.10)
        high_cutoff = df['Price'].quantile(0.90)
        clean_df = df[(df['Price'] >= low_cutoff) & (df['Price'] <= high_cutoff)]

    stats = {
        "min": clean_df['Price'].min(),
        "max": clean_df['Price'].max(),
        "avg": clean_df['Price'].mean(),
        "count": len(clean_df),
        "valid_df": clean_df
    }
    
    return stats