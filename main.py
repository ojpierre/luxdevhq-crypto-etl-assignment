import argparse
from etl.extract import extract
from etl.transform import transform
from etl.load import load

def run_pipeline(symbol: str):
    """Runs the full Extract -> Transform -> Load pipeline for one symbol."""
    print(f"\n{'='*50}")
    print(f"  Starting ETL for: {symbol}")
    print(f"{'='*50}")

    # Step 1: Extract raw data from both APIs
    raw_data = extract(symbol)

    # Step 2: Transform - convert USD to KES
    clean_data = transform(raw_data)

    # Step 3: Load - print the final report
    load(clean_data)

if __name__ == "__main__":
    # Parse the --symbol flag passed from the command line or docker run
    parser = argparse.ArgumentParser(
        description="CryptoKES ETL - Fetch a Binance crypto price and convert it to KES."
    )
    parser.add_argument(
        "--symbol",
        required=True,
        help="Binance trading pair(s), comma-separated. E.g. BTCUSDT or BTCUSDT,ETHUSDT"
    )

    args = parser.parse_args()

    # Support multiple symbols separated by commas
    symbols = [s.strip().upper() for s in args.symbol.split(",")]

    for symbol in symbols:
        try:
            run_pipeline(symbol)
        except Exception as e:
            print(f"[FAILED] Pipeline failed for {symbol}: {e}")
