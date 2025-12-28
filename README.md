# Indian Stock Market Analyzer

A quantitative Python tool for analyzing Indian Stock Market (NSE) performance. It categorizes stocks into **Large Cap**, **Mid Cap**, and **Small Cap** and applies specific scoring algorithms based on the user's selected timeframe.

---

## Features

### Market Coverage
Tracks over 200 companies, including:
- **NIFTY 50 & NIFTY Next 50** (Large Cap)
- **NIFTY Midcap 100**
- **NIFTY Smallcap 100**

### Flexible Timeframes
- **1 Week / 1 Year**  
  Analyzes standard **Cumulative Growth %** and **Volatility**
- **1 Month**  
  Applies a proprietary **Exponential Recency Score**

### Practitioner Logic (Monthly Mode)
- **Exponential Decay**  
  Recent gains are weighted significantly higher than older gains to capture momentum
- **Crash Penalty**  
  Days with >2% drops are penalized heavily (2x weight) to filter out high-risk assets
- **Robust Error Handling**  
  Automatically detects and skips delisted or invalid tickers without crashing the application

---

## Installation

### Clone the repository
```bash
git clone https://github.com/your-username/indian-stock-analyzer.git
```
### Install dependencies
```bash
cd indian-stock-analyzer
pip install -r requirements.txt
```
### Usage
Run the main script from your terminal:
```bash
python main.py
```
Follow the on-screen prompts to select your timeframe:
- 1 Week: Best for spotting short-term trends or breakouts
- 1 Month: Best for momentum/swing trading (uses the Recency Score algorithm)
- 1 Year: Best for long-term investment analysis (uses Cumulative Growth)

### The "Recency Score" Algorithm

For monthly analysis, we do not use simple % return. Instead, we use a weighted scoring system:

**Decay**: Weights are generated on an exponential curve. A green day yesterday is worth significantly more than a green day 3 weeks ago.

**Penalty**: If a stock drops more than 2% in a single day, the negative contribution is multiplied by 2x. This penalizes downside volatility heavily.

---
## Disclaimer
This tool is provided for educational and research purposes only. It is not financial advice. Always perform your own fundamental analysis before making investment decisions.