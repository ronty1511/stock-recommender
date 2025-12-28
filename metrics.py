import numpy as np
import pandas as pd
from config import CRASH_THRESHOLD, PENALTY_MULTIPLIER, DECAY_RATE


def calculate_weighted_recency_score(df_prices):
    """
    Calculates score based on exponential recency weights + crash penalty.
    Ideally used for Monthly (1mo) data.
    """
    # fill_method=None to avoid FutureWarning
    daily_returns = df_prices.pct_change(fill_method=None).dropna()
    n_days = len(daily_returns)
    if n_days == 0:
        return pd.DataFrame()

    # Exponential Decay Weights
    # linspace(-3, 0) -> exp(-3) is approx 0.05, exp(0) is 1.0
    weights = np.exp(np.linspace(-DECAY_RATE, 0, n_days))
    scores = []

    for ticker in daily_returns.columns:
        stock_returns = daily_returns[ticker].values
        weighted_sum = 0

        for i in range(n_days):
            daily_ret = stock_returns[i]
            day_weight = weights[i]
            contribution = daily_ret * day_weight

            # Crash Penalty
            if daily_ret < CRASH_THRESHOLD:
                contribution *= PENALTY_MULTIPLIER

            weighted_sum += contribution

        positive_days = np.sum(stock_returns > 0)
        crashes = np.sum(stock_returns < CRASH_THRESHOLD)
        volatility = np.std(stock_returns) * 100

        scores.append({
            'Ticker': ticker,
            'Recency_Score': weighted_sum * 100,
            'Positive_Days': positive_days,
            'Crashes': crashes,
            'Volatility_Pct': volatility
        })

    return pd.DataFrame(scores)


def calculate_cumulative_growth(df_prices):
    """
    Calculates standard cumulative growth.
    Ideally used for Weekly (1wk) or Yearly (1y) data.
    """
    growth_stats = []
    daily_returns = df_prices.pct_change(fill_method=None)

    for ticker in df_prices.columns:
        series = df_prices[ticker].dropna()
        if len(series) < 2:
            growth_stats.append({
                'Ticker': ticker,
                'Growth_Pct': 0.0,
                'Positive_Days': 0,
                'Crashes': 0,
                'Volatility_Pct': 0.0
            })
            continue

        start_price = series.iloc[0]
        end_price = series.iloc[-1]
        growth = ((end_price - start_price) / start_price) * 100

        if ticker in daily_returns.columns:
            ticker_returns = daily_returns[ticker].dropna()
            pos_days = np.sum(ticker_returns > 0)
            crashes = np.sum(ticker_returns < CRASH_THRESHOLD)
            volatility = np.std(ticker_returns) * 100
        else:
            pos_days = 0
            crashes = 0
            volatility = 0.0

        growth_stats.append({
            'Ticker': ticker,
            'Growth_Pct': growth,
            'Positive_Days': pos_days,
            'Crashes': crashes,
            'Volatility_Pct': volatility
        })

    return pd.DataFrame(growth_stats)