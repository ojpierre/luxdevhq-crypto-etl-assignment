def transform(raw_data: dict) -> dict:
    """
    Takes the raw extracted data and calculates the approximate KES price.
    Note: Binance prices are in USDT, so we treat 1 USDT as 1 USD (approximation).
    """
    symbol = raw_data["symbol"]
    crypto_price_usd = raw_data["crypto_price_usd"]
    usd_kes_rate = raw_data["usd_kes_rate"]
    extracted_at = raw_data["extracted_at"]

    # Core transformation: multiply the crypto price (in USD) by the exchange rate
    crypto_price_kes = crypto_price_usd * usd_kes_rate

    return {
        "symbol": symbol,
        "price_usdt": crypto_price_usd,
        "usd_kes_rate": usd_kes_rate,
        "price_kes": crypto_price_kes,
        "extracted_at": extracted_at,
        "source": "binance",
        "status": "success"
    }
