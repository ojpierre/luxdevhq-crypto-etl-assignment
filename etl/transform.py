def transform(raw_data: dict) -> dict:
    """
    Takes the raw extracted data and calculates the approximate KES price.
    Note: Binance prices are in USDT, so we treat 1 USDT as 1 USD (approximation).
    """
    print("[TRANSFORM] Calculating approximate KES value...")

    symbol = raw_data["symbol"]
    crypto_price_usd = raw_data["crypto_price_usd"]
    usd_kes_rate = raw_data["usd_kes_rate"]

    # Core transformation: multiply the crypto price (in USD) by the exchange rate
    crypto_price_kes = crypto_price_usd * usd_kes_rate

    return {
        "symbol": symbol,
        "crypto_price_usd": crypto_price_usd,
        "usd_kes_rate": usd_kes_rate,
        "crypto_price_kes": crypto_price_kes,
    }
