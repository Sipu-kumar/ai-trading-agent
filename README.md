# 📊 AI Trading Agent

An AI-powered stock trading assistant that combines **real-time market data** from Yahoo Finance with **Google Gemini AI** to provide intelligent trading decisions (BUY / SELL / HOLD).

## 🚀 Features

- **Trading Agent** — Fetches real stock data, calculates average vs current price, and gives BUY/SELL/HOLD decisions
- **LLM Agent** — Uses Google Gemini AI to provide company overviews and financial insights
- **Smart Stock Search** — Type company names (e.g., "Siemens Energy India") and it auto-resolves to the correct ticker symbol
- **Price Chart** — Visualizes stock price trends with matplotlib graphs
- **Auto-Retry** — Handles API rate limits and server errors with automatic retries and fallback models

## 📁 Project Structure

```
ai-trading-agent/
├── .env                        # API keys (create this yourself)
├── .gitignore                  # Git ignore rules
├── main.py                     # CLI entry point
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── app/
    ├── agents/
    │   ├── rag_agent.py        # Gemini LLM agent (company insights)
    │   └── trading_agent.py    # Trading agent (Yahoo Finance data)
    ├── data/                   # Data storage (future use)
    ├── llm/
    │   └── gemini_client.py    # Gemini API client with retry logic
    └── utils/
        └── config.py           # Environment config loader
```

## 🛠️ Prerequisites

- **Python 3.10+**
- **Google Gemini API Key** (free)

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-trading-agent.git
cd ai-trading-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Click **"Create API Key"**
3. Copy the generated key

### 4. Create `.env` file

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

> ⚠️ **Never commit your `.env` file!** It's already in `.gitignore`.

## ▶️ Usage

### Run the Trading Agent

```bash
python main.py
```

### Example Input

```
📊 Trading Agent
Enter stock (e.g., TCS.NS): tcs
Enter start date (YYYY-MM-DD): 2025-01-01
Enter end date (YYYY-MM-DD): 2025-05-01
```

### Example Output

```
✅ Found: TCS.NS
📥 Fetching data for TCS.NS...

  Stock: TCS.NS
  Current Price: 3578.64
  Average Price: 3547.93

  Decision: 📈 BUY
```

### Stock Input Formats

You can enter stocks in any of these formats:

| Input | Example |
|---|---|
| **Ticker symbol** | `TCS.NS`, `AAPL`, `RELIANCE.NS` |
| **Short name** | `tcs`, `reliance`, `infy` |
| **Full company name** | `Siemens Energy India Ltd`, `Tata Motors` |

### Common Indian Stock Suffixes

| Suffix | Exchange |
|---|---|
| `.NS` | National Stock Exchange (NSE) |
| `.BO` | Bombay Stock Exchange (BSE) |

## 🔑 API Keys Required

| API | Required | Free Tier | Get Key |
|---|---|---|---|
| **Google Gemini** | Yes | ✅ Free | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) |
| **Yahoo Finance** | No (via yfinance) | ✅ Free | No key needed |

## 🧰 Tech Stack

- **Python** — Core language
- **Google Gemini AI** — LLM for company analysis
- **yfinance** — Yahoo Finance data fetching
- **pandas** — Data manipulation
- **matplotlib** — Chart visualization
- **python-dotenv** — Environment variable management

## 📜 License

This project is for educational purposes. Use trading insights at your own risk.

---

⭐ **Star this repo** if you found it useful!
