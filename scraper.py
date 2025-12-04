import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
from datetime import datetime, timedelta

# --- CONFIGURATION: BLACKLIST ---
# If any of these words appear in the title, we skip the ad.
BANNED_KEYWORDS = [
    "rent", "hire", "lease", "booking", "wanted", # Rentals/Services
    "spare", "parts", "wrecking", "dismantling",  # Parts categories
    "bumper", "light", "lamp", "mirror", "door", "glass", "shock", "absorber", # Body parts
    "radiator", "engine", "gearbox", "clutch", "brake", "pad", "filter", "oil", # Mechanical
    "tyre", "wheel", "rim", "alloy", "battery", "seat", "cover", "mat", "carpet", # Accessories
    "audio", "speaker", "camera", "sensor", "alarm", "key", "remote", # Electronics
    "handle", "wiper", "bonnet", "fender", "buffer", "body kit", "fairing" # More parts
]

def parse_relative_time(time_str):
    now = datetime.now()
    time_str = time_str.lower().strip()
    try:
        if 'minute' in time_str:
            val = int(re.search(r'(\d+)', time_str).group(1))
            return now - timedelta(minutes=val)
        elif 'hour' in time_str:
            val = int(re.search(r'(\d+)', time_str).group(1))
            return now - timedelta(hours=val)
        elif 'day' in time_str:
            val = int(re.search(r'(\d+)', time_str).group(1))
            return now - timedelta(days=val)
        elif 'week' in time_str:
            val = int(re.search(r'(\d+)', time_str).group(1))
            return now - timedelta(weeks=val)
        elif 'month' in time_str:
            val = int(re.search(r'(\d+)', time_str).group(1))
            return now - timedelta(days=val*30)
        return now
    except:
        return now

def get_ikman_data(search_query, max_days=14):
    base_url = "https://ikman.lk/en/ads/sri-lanka"
    params = {'query': search_query, 'sort': 'date', 'order': 'desc'}
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

    try:
        response = requests.get(base_url, headers=headers, params=params)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        ads = soup.find_all('li', class_='normal--2QYVk')
        
        data = [] 
        current_time = datetime.now()

        for ad in ads:
            # 1. EXTRACT TITLE
            title_tag = ad.find('h2')
            title = title_tag.text.strip() if title_tag else "Unknown"
            
            # --- FILTER CHECK 1: KEYWORDS ---
            # If the title contains a banned word, SKIP IT immediately
            if any(word in title.lower() for word in BANNED_KEYWORDS):
                continue

            # 2. EXTRACT PRICE
            price_tag = ad.find('div', class_=lambda v: v and 'price' in v)
            price = price_tag.text.strip() if price_tag else "0"
            
            # 3. EXTRACT LINK
            link_tag = ad.find('a', href=True)
            link = "https://ikman.lk" + link_tag['href'] if link_tag else "#"

            # 4. EXTRACT YEAR
            year_matches = re.findall(r'\b(19[8-9]\d|20[0-5]\d)\b', title)
            year = str(max([int(y) for y in year_matches])) if year_matches else "Unknown"

            # 5. EXTRACT TIME
            content_div = ad.find('div', class_=lambda v: v and 'content' in v)
            full_text = content_div.get_text(separator="|") if content_div else ""
            time_match = re.search(r'(\d+\s+(minute|hour|day|week|month)s?\s+ago)', full_text, re.IGNORECASE)
            time_str = time_match.group(1) if time_match else "Just now"
            
            # --- FILTER CHECK 2: DATE ---
            ad_date = parse_relative_time(time_str)
            days_old = (current_time - ad_date).days
            if days_old > max_days:
                continue 

            # 6. EXTRACT CONDITION
            condition_match = re.search(r'\((Used|Brand New|Reconditioned)\)', title, re.IGNORECASE)
            condition = condition_match.group(1) if condition_match else "Used"

            data.append({
                'Model': title,
                'Year': year,
                'Price_Str': price,
                'Condition': condition,
                'Days_Ago': days_old,
                'Link': link
            })
            
        return pd.DataFrame(data)

    except Exception as e:
        print(f"Error: {e}")
        return pd.DataFrame()