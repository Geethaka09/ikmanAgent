import streamlit as st
import pandas as pd
from scraper import get_ikman_data
from analyst import analyze_market

# --- UI CONFIGURATION ---
st.set_page_config(page_title="Ikman Valuator", page_icon="💰", layout="wide")

st.title("💰 Ikman.lk Market Valuator")
st.markdown("Find the **Real Market Price** based on live data.")

# --- SIDEBAR (User Input) ---
with st.sidebar:
    st.header("Search Settings")
    
    # 1. The Search Box
    query = st.text_input("Product Name", "iPhone 11")
    
    # 2. THE NEW SLIDER (Controls the date filter)
    # Default is 60 days (2 months), Max is 90 days.
    days_back = st.slider("Analyze ads from last:", min_value=7, max_value=90, value=60, step=7, format="%d days")
    
    st.info(f"Searching for **{query}** listings posted in the last **{days_back} days**.")
    
    search_btn = st.button("Analyze Market", type="primary")

# --- MAIN APP LOGIC ---
if search_btn:
    with st.spinner(f"Agents are scraping data from the last {days_back} days..."):
        
        # PASS THE SLIDER VALUE TO THE SCRAPER
        raw_df = get_ikman_data(query, max_days=days_back)
        
        if not raw_df.empty:
            results = analyze_market(raw_df)
            
            if "error" in results:
                st.error(results["error"])
            else:
                st.success(f"Analysis Complete! Found {results['count']} valid listings.")
                
                # Big Metrics
                col1, col2, col3 = st.columns(3)
                col1.metric("Lowest Fair Price", f"Rs {results['min']:,.0f}")
                col2.metric("Market Average", f"Rs {results['avg']:,.0f}")
                col3.metric("Highest Fair Price", f"Rs {results['max']:,.0f}")
                
                # --- NEW: VISUALIZATION ---
                st.markdown("### 📊 Price Distribution")
                # Create a simple bar chart of the prices
                st.bar_chart(results['valid_df']['Price'])

                # Recommendation Box
                st.subheader("🤖 Agent's Advice")
                st.info(f"To sell quickly, list at **Rs {results['avg']:,.0f}**. "
                        f"If buying, negotiate anything above **Rs {results['min']:,.0f}**.")

                # Show the Data Table
                with st.expander("View Raw Data"):
                    # We show the 'Days_Ago' column now so you can verify the dates
                    st.dataframe(results['valid_df'][['Model', 'Price_Str', 'Condition', 'Days_Ago', 'Link']])
                    
        else:
            st.error("No ads found in this time range! Try increasing the days or changing the name.")