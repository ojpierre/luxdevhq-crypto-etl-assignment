# CryptoKES ETL — Project Overview

This document explains each file in this project and how they all fit together.

## What This Project Does

This is an ETL (Extract, Transform, Load) pipeline that:
1. **Extracts** the live price of a cryptocurrency (e.g. Bitcoin) from the Binance API
2. **Extracts** the current USD to Kenyan Shilling (KES) exchange rate from the Frankfurter API
3. **Transforms** the data by converting the crypto price from USD to KES
4. **Loads** (prints) a clean, readable report to the terminal

The whole thing runs inside a Docker container, so anyone can run it with a single command — no Python installation needed.

---

## File-by-File Breakdown

### `etl/extract.py`
This is the **Extract** phase. It has two functions:
- `get_crypto_price(symbol)` — hits the Binance API to get the live price for a coin like BTCUSDT
- `get_usd_kes_rate()` — hits the Frankfurter API to get the current USD/KES conversion rate

Both functions include timeout and error handling so the pipeline does not crash silently.

### `etl/transform.py`
This is the **Transform** phase. It takes the raw numbers from the extract phase and multiplies the crypto price by the exchange rate to get the KES value. It returns a clean dictionary ready for display.

### `etl/load.py`
This is the **Load** phase. It takes the clean data and prints it as a nicely formatted report to the terminal. In a production system, this is where you might write to a database or a file instead.

### `etl/__init__.py`
An empty file (with a comment) that tells Python to treat the `etl` folder as a package. This is what allows us to do `from etl.extract import extract` in `main.py`.

### `main.py`
The **Orchestrator**. This is the file that runs when Docker starts the container. It:
- Uses `argparse` to read the `--symbol` flag from the command line
- Loops through the symbols (you can pass multiple, comma-separated)
- Calls extract ? transform ? load for each one

### `requirements.txt`
Lists the Python libraries the project needs. Currently just `requests` for making HTTP calls to the APIs.

### `Dockerfile`
The instructions Docker uses to build the image. It:
1. Starts from an official Python 3.12 slim image
2. Copies and installs `requirements.txt`
3. Copies all source code
4. Sets the entrypoint to `python main.py`

### `README.md`
The user-facing documentation. It explains how to pull and run the Docker image, shows example output, and documents the project structure for other engineers.

---

## How to Run It

### Using Docker (Recommended)
```bash
docker run --rm ojpierre/binance-etl --symbol BTCUSDT
```

### Locally with Python
```bash
pip install -r requirements.txt
python main.py --symbol BTCUSDT
```

### Build the Docker Image Yourself
```bash
docker build -t ojpierre/binance-etl .
docker run --rm ojpierre/binance-etl --symbol ETHUSDT
```
