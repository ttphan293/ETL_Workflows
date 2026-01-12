# Sample Parquet generator

This small utility creates example Parquet files in the `sample_files/` directory.

Usage (Windows PowerShell):

1. Create a virtual environment and install dependencies:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
```

2. Run the generator script:

```powershell
python .\scripts\generate_parquet.py
```

3. The generated files will be written to `sample_files/` (users.parquet, transactions.parquet, logs.parquet).

Notes:
- The script uses pandas with the pyarrow engine to write Parquet files.
- If you want more files or partitioned outputs, modify `scripts/generate_parquet.py` accordingly.
