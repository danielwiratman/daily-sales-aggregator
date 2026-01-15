#!/bin/bash

echo ">>> 1. Setup Postgres DB"

export PGHOST=localhost
export PGPORT=15432
export PGUSER=postgres
export PGPASSWORD=airflow

dropdb --if-exists my-super-secret-sales-db-password
createdb sales_db
psql sales_db -f sql/seed_orders.sql

echo ">>> 2. Generate sample products"

python gen_sample_products.py
