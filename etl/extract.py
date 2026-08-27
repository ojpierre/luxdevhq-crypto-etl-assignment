import requests

BINANCE_URL = "https://api.binance.com/api/v3/ticker/price"
# Free exchange rate API - no key needed
FX_URL = "https://api.exchangerate-api.com/v4/latest/USD"

def get_crypto_price(symbol: str) -> float:
    """Fetch live spot price from Binance for a given trading pair (e.g. BTCUSDT)."""
    print(f"[EXTRACT] Fetching {symbol} from Binance...")
    try:
        response = requests.get(BINANCE_URL, params={"symbol": symbol}, timeout=10)
        response.raise_for_status()
        data = response.json()
        # Binance returns the price as a string, so we convert it to float
        return float(data["price"])
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Could not fetch Binance price: {e}")
        raise

def get_usd_kes_rate() -> float:
    """Fetch the current USD to KES exchange rate."""
    print("[EXTRACT] Fetching USD/KES exchange rate...")
    try:
        response = requests.get(FX_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        # The rate lives inside the "rates" dictionary
        return float(data["rates"]["KES"])
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Could not fetch exchange rate: {e}")
        raise

def extract(symbol: str) -> dict:
    """Run both extractions and return raw data as a dictionary."""
    crypto_price_usd = get_crypto_price(symbol)
    usd_kes_rate = get_usd_kes_rate()
    return {
        "symbol": symbol,
        "crypto_price_usd": crypto_price_usd,
        "usd_kes_rate": usd_kes_rate,
    }
