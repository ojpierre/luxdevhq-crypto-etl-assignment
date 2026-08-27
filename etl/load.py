def load(data: dict):
    """
    Prints a clean, formatted report to the terminal.
    This is our "load" step - the final destination for the processed data.
    """
    print()
    print("-" * 50)
    print("  BINANCE CRYPTO PRICE (KES)")
    print("-" * 50)
    print(f"  Symbol:            {data['symbol']}")
    print(f"  Price USDT:        ${data['crypto_price_usd']:,.2f}")
    print(f"  USD/KES Rate:      {data['usd_kes_rate']:,.2f}")
    print(f"  Approx. Price KES: KSh {data['crypto_price_kes']:,.2f}")
    print("-" * 50)
    print("  Source: Binance + Frankfurter FX")
    print("  Status: SUCCESS")
    print("-" * 50)
    print()
