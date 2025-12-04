# 💰 Ikman Valuator (AI Agent)

> **"Sellers want the highest price. Buyers want the lowest. This Agent finds the *Fair* price."**

**Ikman Valuator** is a Multi-Agent System designed to bridge the "information gap" in the Sri Lankan second-hand market. By scraping real-time data from `ikman.lk` and filtering out noise, it utilizes statistical analysis to estimate the true market value of vehicles and electronics.

---

## 🧩 Architecture

This project employs a **Multi-Agent Workflow** to process raw market data:

### 1. 🕵️ Agent A (The Scraper)
* **Live Connection:** Connects to `ikman.lk` to fetch real-time listings.
* **Deep Parsing:** Extracts hidden details such as **Model Year**, **Condition**, and **Posted Date** from the HTML.
* **Timekeeper Logic:** Applies a configurable filter (7 to 90 days) to ignore obsolete or stale advertisements.

### 2. 🧠 Agent B (The Analyst)
* **Smart Filtering:** Uses blacklist logic and price-ratios to detect and discard "Spare Parts" and "Rentals" that are miscategorized as full vehicles.
* **Outlier Detection:** Removes statistical anomalies (suspiciously cheap or overpriced listings) to calculate a clean, accurate market average.

### 3. 📊 The Dashboard
* **Reactive UI:** A Streamlit interface that visualizes price distributions.
* **Actionable Insights:** Provides clear "Buy/Sell" zones based on calculated market averages.

---

## 🚀 Key Features

* ✅ **Real-Time Data Pipeline:** Fetches fresh data on-demand; eliminates reliance on stale databases.
* ✅ **Intelligent Noise Reduction:** Automatically distinguishes between a vehicle (e.g., "Toyota Vitz" @ Rs 6M) and a part (e.g., "Toyota Vitz Bumper" @ Rs 15k).
* ✅ **Model Year Extraction:** Utilizes Regex to identify manufacturing years from listing titles for accurate valuation.
* ✅ **Interactive Market Window:** Users can adjust the date range (e.g., last 14 days vs. last 2 months) via a slider.

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.10+ |
| **Frontend** | Streamlit |
| **Data Processing** | Pandas, NumPy |
| **Web Scraping** | BeautifulSoup4, Requests |
| **Logic Core** | Regular Expressions (Regex) |

---

## 📦 Installation & Setup

1.  **Clone the repository**
    ```bash
    git clone https://github.com/YOUR_USERNAME/ikmanAgent.git
    cd ikmanAgent
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Agent**
    ```bash
    streamlit run app.py
    ```

4.  **Access the Dashboard**
    The application will launch automatically in your browser at:
    `http://localhost:8501`

---

## 📂 Project Structure

```text
ikmanAgent/
├── app.py           # The Frontend (Streamlit Dashboard)
├── scraper.py       # Agent A: Fetches and parses HTML data
├── analyst.py       # Agent B: Cleans data and calculates stats
├── requirements.txt # Project dependencies
├── .gitignore       # System file to ignore junk data
└── README.md        # Project documentation
```

---

## ⚖️ Legal Disclaimer

**This software is developed for educational and research purposes only.**

* **Not Affiliated:** This project is not affiliated, associated, authorized, endorsed by, or in any way officially connected with **ikman.lk**, Saltside Technologies, or any of their subsidiaries.
* **Data Usage:** All scraped data belongs to the respective copyright owners. This tool must not be used to copy data for commercial intent or to replicate the target platform.
* **Responsibility:** The developers assume no liability for any misuse of this software. Users are responsible for complying with the target website's `robots.txt` policy and terms of service. **Please scrape responsibly and do not flood the servers with excessive requests.**