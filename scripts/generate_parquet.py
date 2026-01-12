from pathlib import Path
import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def make_users(n=100, seed=42):
    rng = np.random.default_rng(seed)
    ids = np.arange(1, n + 1)
    names = [f"user_{i}" for i in ids]
    emails = [f"{name}@example.com" for name in names]
    start = datetime(2020, 1, 1)
    signup_dates = [start + timedelta(days=int(x)) for x in rng.integers(0, 2000, size=n)]
    active = rng.choice([True, False], size=n, p=[0.8, 0.2])
    score = np.round(rng.normal(loc=50, scale=15, size=n).clip(0, 100), 2)

    df = pd.DataFrame({
        "user_id": ids,
        "name": names,
        "email": emails,
        "signup_date": pd.to_datetime(signup_dates),
        "active": active,
        "score": score,
    })
    return df


def make_transactions(user_df, n=500, seed=1):
    rng = np.random.default_rng(seed)
    txn_ids = np.arange(1, n + 1)
    user_ids = rng.choice(user_df["user_id"].values, size=n)
    amounts = np.round(rng.uniform(1.0, 500.0, size=n), 2)
    currencies = rng.choice(["USD", "EUR", "GBP"], size=n, p=[0.7, 0.2, 0.1])
    now = datetime.utcnow()
    timestamps = [now - timedelta(days=int(x)) for x in rng.integers(0, 365 * 3, size=n)]
    status = rng.choice(["pending", "completed", "failed"], size=n, p=[0.05, 0.9, 0.05])

    df = pd.DataFrame({
        "transaction_id": txn_ids,
        "user_id": user_ids,
        "amount": amounts,
        "currency": currencies,
        "timestamp": pd.to_datetime(timestamps),
        "status": status,
    })
    return df


def make_logs(n=300, seed=7):
    rng = np.random.default_rng(seed)
    log_ids = np.arange(1, n + 1)
    levels = rng.choice(["DEBUG", "INFO", "WARN", "ERROR"], size=n, p=[0.2, 0.6, 0.15, 0.05])
    now = datetime.utcnow()
    created_at = [now - timedelta(seconds=int(x)) for x in rng.integers(0, 1000000, size=n)]
    messages = [f"Sample log message {i}" for i in log_ids]
    # small JSON-like payloads
    payload = [{"attempt": int(rng.integers(1, 5)), "ok": bool(rng.choice([0, 1]))} for _ in range(n)]

    df = pd.DataFrame({
        "log_id": log_ids,
        "level": levels,
        "message": messages,
        "created_at": pd.to_datetime(created_at),
        "payload": payload,
    })
    return df


def write_parquets(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    users = make_users(n=200)
    transactions = make_transactions(users, n=800)
    logs = make_logs(n=400)

    users_path = output_dir / "users.parquet"
    transactions_path = output_dir / "transactions.parquet"
    logs_path = output_dir / "logs.parquet"

    # Use pyarrow engine for consistency and good Parquet support
    users.to_parquet(users_path, engine="pyarrow", index=False)
    transactions.to_parquet(transactions_path, engine="pyarrow", index=False)
    # payload column contains dicts; pyarrow will store them as struct or binary depending on versions.
    logs.to_parquet(logs_path, engine="pyarrow", index=False)

    print("Wrote files:")
    for p in [users_path, transactions_path, logs_path]:
        print(f" - {p} ({p.stat().st_size} bytes)")


if __name__ == "__main__":
    # Resolve workspace sample_files relative to repository layout
    base = Path(__file__).resolve().parents[1]
    out = base / "sample_files"
    write_parquets(out)
