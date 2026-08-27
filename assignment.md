# Assignment: CryptoKES ETL — Dockerized Binance Crypto Price Extractor

> Received from LuxDevHQ — Week of 24th August 2026

---

## Project Brief

Build a Python ETL application that:
- Extracts cryptocurrency prices from Binance
- Retrieves the current USD/KES exchange rate
- Converts the crypto value to Kenyan Shillings
- Packages the application into a Docker image

The final application should be runnable using:

```bash
docker run --rm <dockerhub-username>/binance-etl --symbol BTCUSDT
```

You will also publish the image to Docker Hub so that another engineer can pull and run it without cloning your source code.

---

## Stand-Up Requirements (Friday Presentation)

Each person should be prepared to share:

- **What you achieved** on the project
- **What you learned** from building it
- **What you are currently working on**
- **Any blockers or challenges** you faced

### Minimum Progress for Check-in (Today at 8:00 PM)
- A working Python script to extract data from Binance
- A started Dockerfile
- Docker installed and running on your machine
- Confirmed you can log into Docker Hub from the terminal (`docker login`)

---

## Reference Links

- Full project instructions: https://github.com/LuxDevHQ/LuxDevHQ-Data-Engineering-Guide/blob/main/projects/beginner/Crypto%20Rate%20ETL%20PROJECT%20INSTRUCTIONS.md
- Binance API: https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT
- Frankfurter FX API: https://api.frankfurter.dev/v1/latest?base=USD&symbols=KES
