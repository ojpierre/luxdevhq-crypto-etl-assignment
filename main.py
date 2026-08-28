import argparse
import sys
from etl.extract import extract
from etl.transform import transform
from etl.load import load

def run_pipeline(symbol: str, output_format: str):
    """Runs the full Extract -> Transform -> Load pipeline for one symbol."""
    if output_format == "table":
        print(f"\n{'='*50}")
        print(f"  Starting ETL for: {symbol}")
        print(f"{'='*50}")

    # Step 1: Extract raw data from both APIs
    try:
        raw_data = extract(symbol)
    except Exception as e:
        print(f"ERROR: {e}")
        sys.exit(1)

    # Step 2: Transform - convert USD to KES
    clean_data = transform(raw_data)

    # Step 3: Load - output to requested format
    try:
        load(clean_data, output_format)
    except Exception as e:
        print(f"ERROR: Failed to load data to {output_format}: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="CryptoKES ETL - Fetch a Binance crypto price and convert it to KES."
    )
    parser.add_argument(
        "--symbol",
        required=True,
        help="Binance trading pair(s), comma-separated. E.g. BTCUSDT or BTCUSDT,ETHUSDT"
    )
    parser.add_argument(
        "--output",
        choices=["table", "json", "csv", "postgres"],
        default="table",
        help="Output format: table (default), json, csv, or postgres."
    )

    args = parser.parse_args()

    symbols = [s.strip().upper() for s in args.symbol.split(",")]

    for symbol in symbols:
        run_pipeline(symbol, args.output)
