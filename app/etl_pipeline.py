import pandas as pd
import duckdb
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def validate_schema(df, expected_columns, df_name):
    missing_cols = [col for col in expected_columns if col not in df.columns]

    if missing_cols:
        raise ValueError(f"{df_name} está faltando colunas: {missing_cols}")


try:
    logging.info("Iniciando pipeline ETL...")

    logging.info("Lendo arquivos CSV...")
    customers = pd.read_csv("data/raw/customers.csv")
    products = pd.read_csv("data/raw/products.csv")
    orders = pd.read_csv("data/raw/orders.csv")
    order_items = pd.read_csv("data/raw/order_items.csv")

    logging.info("Validando schema...")

    validate_schema(customers,
        ["customer_id", "customer_name", "city", "state", "signup_date"],
        "customers"
    )

    validate_schema(products,
        ["product_id", "product_name", "category", "price"],
        "products"
    )

    validate_schema(orders,
        ["order_id", "customer_id", "order_date", "status"],
        "orders"
    )

    validate_schema(order_items,
        ["order_item_id", "order_id", "product_id", "quantity", "unit_price"],
        "order_items"
    )

    logging.info("Validando tipos de dados...")

    if not pd.api.types.is_numeric_dtype(order_items["quantity"]):
        raise ValueError("quantity deve ser numérico")

    if not pd.api.types.is_numeric_dtype(order_items["unit_price"]):
        raise ValueError("unit_price deve ser numérico")

    logging.info("Validando qualidade dos dados...")

    if customers["customer_id"].isnull().any():
        raise ValueError("customer_id contém valores nulos")

    if (order_items["quantity"] <= 0).any():
        raise ValueError("quantity inválida (<= 0)")

    logging.info("Transformando dados...")

    orders["order_date"] = pd.to_datetime(orders["order_date"])
    customers = customers.dropna()

    order_items["total_price"] = order_items["quantity"] * order_items["unit_price"]

    df = order_items.merge(orders, on="order_id") \
                    .merge(customers, on="customer_id") \
                    .merge(products, on="product_id")

    logging.info(f"Dataset final com {len(df)} registros")

    logging.info("Salvando dados processados...")
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    df.to_csv("data/processed/analytics.csv", index=False)

    logging.info("Carregando dados no DuckDB...")
    con = duckdb.connect("data/warehouse.db")

    con.execute("CREATE OR REPLACE TABLE raw AS SELECT * FROM order_items")
    con.execute("CREATE OR REPLACE TABLE trusted AS SELECT * FROM df")
    con.execute("CREATE OR REPLACE TABLE analytics AS SELECT * FROM df")

    logging.info("Pipeline executado com sucesso!")

except Exception as e:
    logging.error(f"Erro no pipeline: {e}")