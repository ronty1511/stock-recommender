import yfinance as yf
import pandas as pd


def fetch_stock_data(tickers, period):
    """
    Fetches historical data for a list of tickers using yfinance.
    Identifies and reports tickers that failed to download.

    Args:
        tickers (list): List of ticker symbols.
        period (str): Timeframe (e.g., '1wk', '1mo', '1y').

    Returns:
        pd.DataFrame: Cleaned dataframe of Close/Adj Close prices.
    """
    print(f"\n[INFO] Fetching data for {len(tickers)} stocks over period: {period}...")

    try:
        # threads=True ensures parallel download for speed
        data = yf.download(tickers, period=period, interval='1d', progress=True, auto_adjust=True, threads=True)

        df_prices = pd.DataFrame()

        # Extract Close prices based on yfinance columns structure
        if 'Close' in data.columns:
            df_prices = data['Close']
        elif 'Adj Close' in data.columns:
            df_prices = data['Adj Close']
        else:
            df_prices = data

        # Ensure DataFrame format
        if isinstance(df_prices, pd.Series):
            df_prices = df_prices.to_frame()

        # Drop columns that are entirely NaN
        df_prices = df_prices.dropna(axis=1, how='all')

        # Identify missing tickers
        if not df_prices.empty:
            downloaded_tickers = set(df_prices.columns)
            requested_tickers = set(tickers)

            failed_tickers = list(requested_tickers - downloaded_tickers)
            failed_tickers.sort()

            if failed_tickers:
                print(f"\n[WARNING] Unable to fetch data for {len(failed_tickers)} stocks:")
                print(", ".join(failed_tickers))
                print("These stocks will be excluded from the report.\n")
        else:
            print("[ERROR] No data fetched. Please check your internet connection or ticker symbols.")
            return pd.DataFrame()

        return df_prices

    except Exception as e:
        print(f"[ERROR] An unexpected error occurred during data fetch: {e}")
        return pd.DataFrame()