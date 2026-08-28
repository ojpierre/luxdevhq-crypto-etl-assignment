import json
import csv
import os
import psycopg2
from psycopg2 import sql

def load_table(data: dict):
    print()
    print("-" * 50)
    print("  BINANCE CRYPTO PRICE (KES)")
    print("-" * 50)
    print(f"  Symbol:            {data['symbol']}")
    print(f"  Price USDT:        ${data['price_usdt']:,.2f}")
    print(f"  USD/KES Rate:      {data['usd_kes_rate']:,.2f}")
    print(f"  Approx. Price KES: KSh {data['price_kes']:,.2f}")
    print("-" * 50)
    print("  Source: Binance + Frankfurter FX")
    print("  Status: SUCCESS")
    print("-" * 50)
    print()

def load_json(data: dict):
    print(json.dumps(data, indent=4))

def load_csv(data: dict):
    os.makedirs("data", exist_ok=True)
    file_path = "data/output.csv"
    
    file_exists = os.path.isfile(file_path)
    
    with open(file_path, mode="a", newline="") as f:
        fieldnames = ["symbol", "price_usdt", "usd_kes_rate", "price_kes", "extracted_at", "source", "status"]
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        
        if not file_exists:
            writer.writeheader()
        writer.writerow(data)

def load_postgres(data: dict):
    # Check if a full connection string was provided (e.g., by Neon)
    database_url = os.environ.get("DATABASE_URL")
    
    if database_url:
        # Use connection string directly
        conn = psycopg2.connect(dsn=database_url)
    else:
        # Fall back to individual variables
        host = os.environ.get("POSTGRES_HOST", "db")
        port = os.environ.get("POSTGRES_PORT", "5432")
        dbname = os.environ.get("POSTGRES_DB", "crypto")
        user = os.environ.get("POSTGRES_USER", "postgres")
        password = os.environ.get("POSTGRES_PASSWORD")
        
        if not password:
            raise ValueError("POSTGRES_PASSWORD or DATABASE_URL environment variable is required for Postgres output.")

        conn = psycopg2.connect(
            host=host,
            port=port,
            dbname=dbname,
            user=user,
            password=password
        )
        
    conn.autocommit = True
    cursor = conn.cursor()

    create_table_query = """
    CREATE TABLE IF NOT EXISTS crypto_prices (
        id SERIAL PRIMARY KEY,
        symbol VARCHAR(20),
        price_usdt NUMERIC,
        usd_kes_rate NUMERIC,
        price_kes NUMERIC,
        extracted_at TIMESTAMP
    );
    """
    cursor.execute(create_table_query)

    insert_query = """
    INSERT INTO crypto_prices (symbol, price_usdt, usd_kes_rate, price_kes, extracted_at)
    VALUES (%s, %s, %s, %s, %s);
    """
    cursor.execute(insert_query, (
        data["symbol"],
        data["price_usdt"],
        data["usd_kes_rate"],
        data["price_kes"],
        data["extracted_at"]
    ))

    cursor.close()
    conn.close()

def load(data: dict, output_format: str):
    """Routes the output to the correct format."""
    if output_format == "table":
        load_table(data)
    elif output_format == "json":
        load_json(data)
    elif output_format == "csv":
        load_csv(data)
    elif output_format == "postgres":
        load_postgres(data)
