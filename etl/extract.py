import requests
import datetime

BINANCE_URL = "https://api.binance.com/api/v3/ticker/price"
FX_URL = "https://api.exchangerate-api.com/v4/latest/USD"

def get_crypto_price(symbol: str) -> float:
    """Fetch live spot price from Binance for a given trading pair (e.g. BTCUSDT)."""
    try:
        response = requests.get(BINANCE_URL, params={"symbol": symbol}, timeout=10)
        # Handle specific 400 bad request (Invalid symbol)
        if response.status_code == 400:
            raise ValueError(f"{symbol} is not a valid Binance trading pair.")
        response.raise_for_status()
        data = response.json()
        return float(data["price"])
    except requests.exceptions.RequestException:
        raise ConnectionError("Unable to connect to Binance API. Please check your internet connection.")

def get_usd_kes_rate() -> float:
    """Fetch the current USD to KES exchange rate."""
    try:
        response = requests.get(FX_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        return float(data["rates"]["KES"])
    except requests.exceptions.RequestException:
        raise ConnectionError("Unable to retrieve the USD/KES exchange rate.")

def extract(symbol: str) -> dict:
    """Run both extractions and return raw data as a dictionary."""
    crypto_price_usd = get_crypto_price(symbol)
    usd_kes_rate = get_usd_kes_rate()
    extracted_at = datetime.datetime.now().isoformat(timespec='seconds')
    
    return {
        "symbol": symbol,
        "crypto_price_usd": crypto_price_usd,
        "usd_kes_rate": usd_kes_rate,
        "extracted_at": extracted_at
    }
