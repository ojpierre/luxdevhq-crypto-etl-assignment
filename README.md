# CryptoKES ETL — Binance Crypto Price Extractor

A containerized Python ETL pipeline that fetches live cryptocurrency prices from Binance, retrieves the current USD/KES exchange rate, and converts the price into Kenyan Shillings.

## Quick Start (No Python needed!)

Pull the image from Docker Hub and run it:

```bash
docker pull ojpierre/binance-etl:latest
docker run --rm ojpierre/binance-etl --symbol BTCUSDT
```

## Try Different Coins

```bash
docker run --rm ojpierre/binance-etl --symbol ETHUSDT
docker run --rm ojpierre/binance-etl --symbol SOLUSDT
docker run --rm ojpierre/binance-etl --symbol BNBUSDT
```

## Run Multiple Coins at Once

```bash
docker run --rm ojpierre/binance-etl --symbol BTCUSDT,ETHUSDT,SOLUSDT
```

## Example Output

```
==================================================
  Starting ETL for: BTCUSDT
==================================================
[EXTRACT] Fetching BTCUSDT from Binance...
[EXTRACT] Fetching USD/KES exchange rate...
[TRANSFORM] Calculating approximate KES value...

--------------------------------------------------
  BINANCE CRYPTO PRICE (KES)
--------------------------------------------------
  Symbol:            BTCUSDT
  Price USDT:        $64,582.31
  USD/KES Rate:      129.15
  Approx. Price KES: KSh 8,340,798.34
--------------------------------------------------
  Source: Binance + Frankfurter FX
  Status: SUCCESS
--------------------------------------------------
```

## How It Works

```
USER
  |
docker run --symbol BTCUSDT
  |
  v
+--------------------+
|  Docker Container  |
+--------------------+
  |             |
  v             v
Binance API   Frankfurter FX API
(BTC price)   (USD/KES rate)
  |             |
  +------+------+
         |
         v
   TRANSFORMATION
   (USDT * KES rate)
         |
         v
      OUTPUT
   (Terminal report)
```

## APIs Used

| API | Purpose | Key Required? |
|-----|---------|---------------|
| [Binance](https://api.binance.com/api/v3/ticker/price) | Live crypto price in USDT | No |
| [Frankfurter](https://api.frankfurter.dev/v1/latest) | USD/KES exchange rate | No |

## Run Locally (with Python)

```bash
git clone https://github.com/ojpierre/binance-etl.git
cd cryptokes-etl
pip install -r requirements.txt
python main.py --symbol BTCUSDT
```

## Build & Push Your Own Image

```bash
docker build -t <your-dockerhub-username>/binance-etl .
docker push <your-dockerhub-username>/binance-etl
```

## Project Structure

```
cryptokes-etl/
+-- etl/
¦   +-- __init__.py     # Makes etl a Python package
¦   +-- extract.py      # Fetches data from Binance + Frankfurter APIs
¦   +-- transform.py    # Converts USD price to KES
¦   +-- load.py         # Prints the final formatted report
+-- main.py             # Entrypoint — handles CLI args and runs the pipeline
+-- requirements.txt    # Python dependencies
+-- Dockerfile          # Container build instructions
+-- README.md           # This file
```

> **Note:** The KES figure is an approximation. Binance quotes crypto pairs in USDT (Tether), not actual USD. This pipeline assumes 1 USDT ˜ 1 USD.
