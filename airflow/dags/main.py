import logging
import os
import requests
import pandas as pd
import sqlite3
from datetime import datetime
from airflow.decorators import dag, task
from airflow.sensors.filesystem import FileSensor
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.providers.sqlite.hooks.sqlite import SqliteHook
from airflow.providers.standard.operators.empty import EmptyOperator

PRODUCTS_CSV_BASEPATH = "/opt/airflow/data"
PRODUCTS_CSV_FILENAME = "products.csv"
OUTPUT_REPORT_PATH = "/opt/airflow/output/daily_report_{date}.csv"
API_URL = "https://jsonplaceholder.typicode.com/users"
POSTGRES_CONN_ID = "postgres_sales"
SQLITE_CONN_ID = "sqlite_default"


@dag(
    schedule="@daily",
)
def sales_aggregator():
    wait_for_products = FileSensor(
        task_id="wait_for_products_csv",
        filepath=PRODUCTS_CSV_FILENAME,
        poke_interval=10,
        timeout=300,
        mode="poke",
    )

    @task
    def extract_products():
        try:
            df = pd.read_csv(os.path.join(PRODUCTS_CSV_BASEPATH, PRODUCTS_CSV_FILENAME))
            logging.info(f"Extracted {len(df)} products.")
            return df.to_dict("records")
        except Exception as e:
            logging.error(f"Failed to read products CSV: {e}")
            raise

    @task
    def extract_orders():
        hook = PostgresHook(postgres_conn_id=POSTGRES_CONN_ID)
        sql = """
            SELECT order_id, customer_id, product_id, quantity, price, order_date 
            FROM orders 
        """
        df = hook.get_pandas_df(sql)
        logging.info(f"Extracted {len(df)} orders.")
        return df.to_dict("records")

    @task
    def extract_customers():
        try:
            response = requests.get(API_URL, timeout=5)
            response.raise_for_status()
            users = response.json()
            # Normalize list of dicts
            df = pd.DataFrame(users)[["id", "name", "email"]]
            df.rename(columns={"id": "customer_id"}, inplace=True)
            logging.info(f"Extracted {len(df)} customers.")
            return df.to_dict("records")
        except requests.exceptions.RequestException as e:
            logging.error(f"API Request failed: {e}")
            raise

    @task
    def transform_data(orders_data, products_data, customers_data):
        if not orders_data:
            logging.warning("No orders found. Returning empty dataset.")
            return {"aggregated": [], "top_products": []}

        df_orders = pd.DataFrame(orders_data)
        df_products = pd.DataFrame(products_data)
        df_customers = pd.DataFrame(customers_data)

        merged = df_orders.merge(df_products, on="product_id", how="left")
        merged = merged.merge(df_customers, on="customer_id", how="left")

        merged.rename(columns={"name_x": "product_name"}, inplace=True)
        merged.rename(columns={"name_y": "customer_name"}, inplace=True)

        merged["revenue"] = merged["quantity"] * merged["price"]

        agg_df = (
            merged.groupby(["product_id", "product_name"])
            .agg(total_revenue=("revenue", "sum"), order_count=("order_id", "count"))
            .reset_index()
        )

        aggregated_records = agg_df.to_dict("records")

        top_5 = agg_df.sort_values(by="total_revenue", ascending=False).head(5)
        top_5_records = top_5.to_dict("records")

        logging.info(f"Aggregated records: {aggregated_records}")
        logging.info(f"Top 5 records: {top_5_records}")
        logging.info(
            f"Low stock check: {df_products[df_products['stock'] < 10].to_dict('records')}"
        )

        return {
            "aggregated": aggregated_records,
            "top_products": top_5_records,
            "low_stock_check": df_products[df_products["stock"] < 10].to_dict(
                "records"
            ),
        }

    @task.branch
    def check_stock_levels(transformation_result):
        """Checks if any product has low stock (< 10)."""
        low_stock_items = transformation_result.get("low_stock_check", [])
        if low_stock_items:
            logging.warning(f"Low stock detected for {len(low_stock_items)} items!")
            return "trigger_alert"
        else:
            logging.info("Stock levels are normal.")
            return "skip_alert"

    @task
    def trigger_alert(transformation_result):
        """Logs alerts for low stock items (simulating Slack msg)."""
        low_stock_items = transformation_result.get("low_stock_check", [])
        for item in low_stock_items:
            alert_msg = (
                f"[ALERT] Low Stock! Product: {item.get('name')} "
                f"(ID: {item.get('product_id')}), Current Stock: {item.get('stock')}"
            )
            logging.error(alert_msg)  # Log as error to be visible
            print(alert_msg)

    @task
    def skip_alert():
        """Dummy task for normal path."""
        logging.info("No alerts triggered.")

    # Task 8: Load to SQLite
    @task
    def load_to_db(transformation_result):
        records = transformation_result.get("aggregated", [])
        if not records:
            return

        # 1. DEFINE ABSOLUTE PATH
        # Avoid relative paths like 'data.db'. Use a full path.
        db_path = "/opt/airflow/output/sqlite.db"

        # Debug: Check if directory exists
        db_dir = os.path.dirname(db_path)
        if not os.path.exists(db_dir):
            logging.error(f"Directory {db_dir} does not exist!")
            raise FileNotFoundError(
                f"Directory {db_dir} must exist for SQLite to create a file."
            )

        try:
            # 2. CONNECT
            # This will create the file if it doesn't exist and the path is valid
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()

            # 3. CREATE TABLE
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS daily_sales (
                    product_id INTEGER,
                    product_name TEXT,
                    total_revenue REAL,
                    order_count INTEGER,
                    run_date DATE
                );
            """)

            # 4. PREPARE DATA
            run_date = datetime.now().date()
            rows = [
                (
                    r["product_id"],
                    r["product_name"],
                    r["total_revenue"],
                    r["order_count"],
                    run_date,
                )
                for r in records
            ]

            # 5. INSERT
            cursor.executemany(
                """
                INSERT INTO daily_sales (product_id, product_name, total_revenue, order_count, run_date)
                VALUES (?, ?, ?, ?, ?);
            """,
                rows,
            )

            # 6. COMMIT AND CLOSE
            conn.commit()
            logging.info(f"Successfully inserted {len(rows)} rows into {db_path}")

        except sqlite3.Error as e:
            logging.error(f"SQLite error: {e}")
            raise
        finally:
            if conn:
                conn.close()

    # Task 9: Generate CSV Report
    @task
    def generate_report(transformation_result, **context):
        """Saves Top 5 products report to CSV."""
        top_products = transformation_result.get("top_products", [])
        if not top_products:
            logging.warning("No data for report.")
            return

        # Dynamic filename with execution date
        date_str = context["ds"]
        filename = OUTPUT_REPORT_PATH.format(date=date_str)

        df = pd.DataFrame(top_products)
        df["rank"] = range(1, len(df) + 1)
        df = df[["rank", "product_name", "total_revenue"]]

        df.to_csv(filename, index=False)
        logging.info(f"Report saved to {filename}")
        logging.info(f"Report rows: {df.to_dict('records')}")

    # --- DAG Dependency Wiring ---

    # 1. Wait for file
    products_available = wait_for_products

    # 2. Extract Data (Parallel)
    prod_data = extract_products()
    order_data = extract_orders()
    cust_data = extract_customers()

    # Make extraction depend on file sensor
    products_available >> prod_data

    # 3. Transform
    transformed = transform_data(order_data, prod_data, cust_data)

    # 4. Branching
    branch_decision = check_stock_levels(transformed)

    # 5. Paths
    alert_task = trigger_alert(transformed)
    skip_task = skip_alert()

    branch_decision >> [alert_task, skip_task]

    join_task = EmptyOperator(
        task_id="join_task", trigger_rule="none_failed_min_one_success"
    )

    # 6. Load & Report (Run after branching is done, regardless of path)
    # trigger_rule='none_failed_min_one_success' ensures it runs if either alert or skip succeeds
    load_task = load_to_db(transformed)
    report_task = generate_report(transformed)

    # Enforce order: Branching must finish before Loading/Reporting
    [alert_task, skip_task] >> join_task

    join_task >> load_task
    join_task >> report_task


sales_aggregator()
