from config import ALL_TICKERS, LARGE_CAP_TICKERS, NEXT_50_TICKERS, MID_CAP_TICKERS, SMALL_CAP_TICKERS
from data_fetcher import fetch_stock_data
from metrics import calculate_weighted_recency_score, calculate_cumulative_growth
from utils import get_user_choice, display_segment_report


def main():
    # 1. Get Inputs
    period = get_user_choice()

    # 2. Fetch Data for ALL tickers at once (Optimization)
    df_prices = fetch_stock_data(ALL_TICKERS, period)

    if df_prices.empty:
        print("No data received. Exiting.")
        return

    # 3. Calculate Metrics for ALL tickers
    print(f"\n[INFO] Analyzing data... (Mode: {'Practitioner Recency' if period == '1mo' else 'Cumulative Growth'})")

    if period == '1mo':
        full_results = calculate_weighted_recency_score(df_prices)
    else:
        full_results = calculate_cumulative_growth(df_prices)

    # 4. Display Reports by Segment
    print("\n" + "=" * 40 + " REPORT SUMMARY " + "=" * 40)

    # Combine Large + Next 50 for the "Large Cap" Report
    TOTAL_LARGE_CAP = LARGE_CAP_TICKERS + NEXT_50_TICKERS

    display_segment_report(full_results, "LARGE CAP (NIFTY 50 & NEXT 50)", TOTAL_LARGE_CAP, period)
    display_segment_report(full_results, "MID CAP (NIFTY MIDCAP 100)", MID_CAP_TICKERS, period)
    display_segment_report(full_results, "SMALL CAP (NIFTY SMALLCAP 100)", SMALL_CAP_TICKERS, period)

    print("\n" + "=" * 95)
    print("NEXT STEPS (Manual):")
    print("Take the top tickers above and investigate their fundamentals.")
    print("=" * 95)


if __name__ == "__main__":
    main()