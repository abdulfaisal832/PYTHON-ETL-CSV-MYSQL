from extract import extract_csv
from transform import transform_data
from load import load_to_mysql
from urllib.parse import quote_plus
# =========================
# DATABASE CONFIG (DIRECT)
# =========================
DB_USER = "root"
DB_PASSWORD = quote_plus("Royalenfeild@6164")  
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "etl_db"

DB_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

print("Using DB URL:", DB_URL)

# =========================
# PIPELINE
# =========================
if __name__ == "__main__":
    raw_df = extract_csv("data/raw/customers.csv")
    clean_df = transform_data(raw_df)
    load_to_mysql(clean_df, "customers", DB_URL)

    print("✅ ETL Pipeline completed successfully")
