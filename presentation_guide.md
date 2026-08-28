# Presentation Guide — CryptoKES ETL Project

Use this as your script and checklist when presenting to the cohort on Friday.

---

## Stand-Up Answers (What to Say)

### What I Achieved
> "I built a fully working ETL pipeline that fetches live cryptocurrency prices from Binance, converts them to Kenyan Shillings using a live exchange rate, and packaged everything into a Docker image that anyone can run."

### What I Learned
> "I learned how to work with real-world REST APIs, how to separate code into Extract, Transform, and Load stages cleanly, and how Docker makes code completely portable — no Python installation needed on the other machine."

### What I am Currently Working On
> "I am pushing my Docker image to Docker Hub so any engineer can pull and run it with a single command."

### Any Blockers
> "The Frankfurter FX API endpoint had changed, so I had to test a few alternatives and switched to exchangerate-api.com, which works great and still requires no API key."

---

## Live Demo Script (Step by Step)

### Step 1 — Show the Project Structure
Open your terminal in VS Code and show the file structure:
```bash
ls
```
Explain each file briefly using `project_overview.md` as your reference.

### Step 2 — Run the Python Script Locally
Show the pipeline running directly:
```bash
python main.py --symbol BTCUSDT
```
Walk through the output — point out the extract, transform, and load stages printing in real time.

### Step 3 — Run Multiple Coins
Show that it supports comma-separated symbols:
```bash
python main.py --symbol BTCUSDT,ETHUSDT,SOLUSDT
```

### Step 4 — Open the Dockerfile
Show the `Dockerfile` and explain:
- We start from a slim Python image to keep it lightweight
- We install dependencies first (Docker caches this layer)
- The `ENTRYPOINT` means `--symbol` goes directly to our script

### Step 5 — Build and Run the Docker Image
```bash
docker build -t ojpierre/binance-etl .
docker run --rm ojpierre/binance-etl --symbol BTCUSDT
```

### Step 6 — Push to Docker Hub
```bash
docker login
docker push ojpierre/binance-etl
```
Then show that anyone can run it with:
```bash
docker run --rm ojpierre/binance-etl --symbol BNBUSDT
```

---

## Key Technical Points to Highlight

1. **Two APIs, zero keys** — Binance and exchangerate-api.com are both free and public.

2. **Error handling** — Each API call has a `try/except` block. If one coin fails, the pipeline moves on to the next rather than crashing entirely.

3. **Separation of concerns** — `extract.py`, `transform.py`, and `load.py` each do exactly one job. This makes the code easy to test, read, and extend.

4. **The USDT ˜ USD assumption** — Be ready to explain that Binance quotes prices in Tether (USDT), not actual USD, but since 1 USDT is pegged to 1 USD, we treat them as equivalent. It is an approximation, not an exact value.

5. **Portability via Docker** — No Python, no pip, no environment setup. Just Docker.

---

## Anticipated Questions and Answers

**Q: Why use Docker for this?**
A: So the pipeline can run on any machine — a cloud server, a colleague's laptop, or a CI/CD system — without worrying about Python versions or installed libraries.

**Q: What does `--rm` mean in the docker run command?**
A: It automatically removes the container after it finishes running. Since our ETL is a one-shot script (not a running server), we do not need the container to stick around.

**Q: Can this write to a database instead of printing?**
A: Absolutely. The `load.py` file is where you would add that. You could use SQLAlchemy to insert the data into PostgreSQL — which is actually what I did in my previous ETL project!

**Q: How would you automate this to run every hour?**
A: You could schedule it with Apache Airflow (which I have already used!), or set up a simple cron job to call the `docker run` command on a schedule.
