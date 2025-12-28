import pandas as pd
from config import ALL_TICKERS


def get_user_choice():
    """Prompts user for timeframe selection."""
    print("\n--- Indian Stock Market Analyzer (Segmented Report) ---")
    print(f"Tracking {len(ALL_TICKERS)} Companies across Market Caps.")
    print("1. 1 Week (Cumulative Growth)")
    print("2. 1 Month (Exponential Recency Score + Crash Penalty)")
    print("3. 1 Year (Cumulative Growth)")

    choice = input("\nSelect timeframe (1/2/3): ").strip()

    if choice == '1':
        return '1wk'
    elif choice == '2':
        return '1mo'
    elif choice == '3':
        return '1y'
    else:
        print("Invalid choice. Defaulting to 1 Month.")
        return '1mo'


def display_segment_report(df_results, category_name, category_tickers, period, top_n=10):
    """
    Filters the master results DataFrame for specific tickers and prints a table.
    """
    # Filter results for tickers in this category
    segment_df = df_results[df_results['Ticker'].isin(category_tickers)].copy()

    # Sort
    sort_col = 'Recency_Score' if period == '1mo' else 'Growth_Pct'
    segment_df = segment_df.sort_values(by=sort_col, ascending=False)

    print(f"\n>>> {category_name} (Top {top_n})")
    print("-" * 95)

    if period == '1mo':
        print(f"{'Ticker':<15} | {'Score':<10} | {'Pos Days':<10} | {'Crashes':<10} | {'Vol %':<10}")
        print("-" * 95)
        for _, row in segment_df.head(top_n).iterrows():
            print(
                f"{row['Ticker']:<15} | {row['Recency_Score']:<10.2f} | {int(row['Positive_Days']):<10} | {int(row['Crashes']):<10} | {row['Volatility_Pct']:.2f}")
    else:
        print(f"{'Ticker':<15} | {'Growth %':<10} | {'Pos Days':<10} | {'Crashes':<10} | {'Vol %':<10}")
        print("-" * 95)
        for _, row in segment_df.head(top_n).iterrows():
            print(
                f"{row['Ticker']:<15} | {row['Growth_Pct']:<10.2f} | {int(row['Positive_Days']):<10} | {int(row['Crashes']):<10} | {row['Volatility_Pct']:.2f}")