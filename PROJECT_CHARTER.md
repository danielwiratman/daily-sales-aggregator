## Project Charter: "Daily Sales Aggregator with Alerts"

---

## 1. Scope

### In Scope

- Build a production-ready Airflow DAG that orchestrates a daily ETL pipeline for sales analytics
- Implement multi-source data extraction (PostgreSQL database, CSV file, REST API)
- Apply 8 core Airflow concepts: Operators, Sensors, XCom, Branching, Retries, Connections, TaskFlow API, Testing
- Create automated stock alerts based on business rules
- Generate analytics outputs (database table + CSV report)
- Document the solution with architecture diagrams and setup instructions

### Out of Scope

- Real-time streaming or event-driven triggers
- Production deployment to cloud (AWS/GCP)—local Docker only
- Complex authentication beyond basic Postgres credentials
- Data quality validation or schema enforcement
- Monitoring dashboards (Grafana/Prometheus)
- CI/CD pipeline setup

---

## 2. Requirements

### Functional Requirements

**FR1: Data Extraction**

- Extract orders from PostgreSQL where `order_date` is within last 7 days
- Read product master data from CSV file in `data/products.csv`
- Fetch customer demographic data from public REST API (JSONPlaceholder)

**FR2: Data Transformation**

- Join orders with products on `product_id`
- Join result with customer data on `customer_id`
- Calculate: `revenue = quantity * price` per order
- Aggregate: Total revenue and order count per product

**FR3: Business Logic**

- Check if any product has `stock < 10` units
- Branch workflow based on stock status:
  - **Path A (Low Stock):** Trigger alert mechanism
  - **Path B (Normal Stock):** Skip alert, proceed to load

**FR4: Alerts**

- Log alert message with product details (simulate Slack notification)
- Include: product name, current stock level, timestamp

**FR5: Data Loading**

- Insert aggregated results into SQLite `analytics.daily_sales` table
- Columns: `product_id`, `product_name`, `total_revenue`, `order_count`, `run_date`

**FR6: Reporting**

- Generate CSV report: Top 5 products by revenue
- Save to `output/daily_report_YYYY-MM-DD.csv`

### Non-Functional Requirements

**NFR1: Reliability**

- API tasks must retry 2 times with 1-minute delay on failure[1]
- DAG must complete within 10 minutes (SLA monitoring)
- File sensor timeout: 5 minutes maximum wait

**NFR2: Maintainability**

- All sensitive data (DB credentials, API URLs) stored in Airflow Connections/Variables[2]
- Code follows PEP8 standards
- Functions documented with docstrings

**NFR3: Observability**

- Each task logs start/completion timestamps
- XCom used to pass row counts between tasks for audit trail[3]
- DAG must be testable via `airflow dags test` command[2]

**NFR4: Idempotency**

- Running DAG multiple times on same date produces identical results
- Use `execution_date` in file naming to avoid overwrites

---

## 3. Deliverables

### 3.1 Inputs

| Input              | Format           | Source                                       | Sample Data Structure                                            | Validation Rules                                      |
| ------------------ | ---------------- | -------------------------------------------- | ---------------------------------------------------------------- | ----------------------------------------------------- |
| **Orders Data**    | PostgreSQL table | `orders` table in `sales_db`                 | `order_id, customer_id, product_id, quantity, price, order_date` | - Must have 500+ rows<br>- Dates span last 30 days    |
| **Product Master** | CSV file         | `data/products.csv`                          | `product_id, name, cost_price, stock`                            | - File size < 1MB<br>- No null values in `product_id` |
| **Customer Data**  | JSON (REST API)  | `https://jsonplaceholder.typicode.com/users` | `[{id, name, email, ...}]`                                       | - Returns HTTP 200<br>- Array of 10 objects           |

### 3.2 Outputs

| Output                 | Format        | Location                             | Update Frequency               | Schema                                                                                     |
| ---------------------- | ------------- | ------------------------------------ | ------------------------------ | ------------------------------------------------------------------------------------------ |
| **Analytics Table**    | SQLite table  | `analytics.db::daily_sales`          | Daily (overwrite for run_date) | `product_id INT, product_name TEXT, total_revenue DECIMAL, order_count INT, run_date DATE` |
| **Sales Report**       | CSV           | `output/daily_report_YYYY-MM-DD.csv` | Daily                          | `rank, product_name, total_revenue` (Top 5 only)                                           |
| **Alert Log**          | Text (stdout) | Airflow task logs                    | On-demand (if stock < 10)      | `[ALERT] Product: {name}, Stock: {stock}, Time: {timestamp}`                               |
| **Execution Metadata** | XCom          | Airflow metadata DB                  | Per task run                   | `orders_extracted: 523, customers_fetched: 10, low_stock_detected: true`                   |

### 3.3 Code Deliverables

1. **`dags/sales_aggregator_dag.py`** - Main DAG definition (150-200 lines)
2. **`docker-compose.yml`** - Airflow + Postgres setup[4]
3. **`data/products.csv`** - Sample product master data
4. **`sql/seed_orders.sql`** - Script to populate orders table
5. **`README.md`** - Setup instructions + architecture diagram
6. **`tests/test_dag_validation.py`** - Basic DAG import test[2]

---

## 4. Quality Metrics

### 4.1 Functional Quality

| Metric                | Target                                                       | Measurement Method                               |
| --------------------- | ------------------------------------------------------------ | ------------------------------------------------ |
| **DAG Validation**    | 100% pass                                                    | `airflow dags list` shows no import errors       |
| **Task Success Rate** | 100% (all 9 tasks green)                                     | Manual trigger + visual inspection in Graph View |
| **Data Accuracy**     | Revenue calculations match manual Excel calculation          | Spot-check 10 random orders                      |
| **Branching Logic**   | Alert triggers only when stock < 10                          | Test with modified `products.csv` (stock = 5)    |
| **Idempotency**       | Re-running same execution_date produces identical output CSV | MD5 hash comparison                              |

### 4.2 Performance Quality

| Metric                  | Target                         | Measurement Method                          |
| ----------------------- | ------------------------------ | ------------------------------------------- |
| **End-to-End Runtime**  | < 5 minutes                    | DAG duration in Airflow UI                  |
| **Sensor Wait Time**    | < 30 seconds (file pre-staged) | Task duration for `wait_for_file`           |
| **API Response Time**   | < 3 seconds                    | Log timestamps in HTTP operator task        |
| **Database Query Time** | < 2 seconds                    | Postgres `EXPLAIN ANALYZE` on extract query |

### 4.3 Code Quality

| Metric                 | Target                       | Measurement Method                       |
| ---------------------- | ---------------------------- | ---------------------------------------- |
| **Code Coverage**      | > 70% for Python functions   | `pytest --cov` (bonus, not required)     |
| **Linting Score**      | 0 errors                     | `flake8 dags/`                           |
| **Documentation**      | Every function has docstring | Manual review                            |
| **Secrets Management** | 0 hardcoded credentials      | `grep -r "password" dags/` returns empty |

### 4.4 Operational Quality

| Metric              | Target                                   | Measurement Method                                 |
| ------------------- | ---------------------------------------- | -------------------------------------------------- |
| **Retry Mechanism** | API task retries 2x on simulated failure | Break API URL, verify 3 total attempts in logs [1] |
| **XCom Usage**      | 3+ values passed between tasks           | Check XCom tab in Airflow UI [3]                   |
| **Error Handling**  | No unhandled exceptions                  | Check task logs for Python tracebacks              |
| **Setup Time**      | New developer can run in < 30 minutes    | Follow README on fresh machine                     |

---

## Acceptance Criteria (Go/No-Go)

✅ **PASS:** All 9 tasks complete successfully with green status  
✅ **PASS:** CSV report exists in `output/` with exactly 5 rows  
✅ **PASS:** SQLite table contains aggregated data for run date  
✅ **PASS:** Alert appears in logs when `products.csv` stock manually set to 5  
✅ **PASS:** DAG can be triggered 3 times without errors (idempotency check)  
✅ **PASS:** README includes Graph View screenshot showing branching

**Portfolio Ready When:** All 6 acceptance criteria met + GitHub repo published with professional README.[5][6]

---

**Estimated Effort:** 6 hours (4 hours development + 1.5 hours testing + 30 min documentation)  
**Success Indicator:** You can explain every task's purpose to a non-technical client in under 2 minutes—this is the **Norgic.id pitch skill**.[7][8]

[1](https://www.getorchestra.io/guides/airflow-concepts-airflow-sla-and-retries)
[2](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)
[3](https://www.linkedin.com/posts/prayas-dash-887b72228_working-with-apache-airflow-has-taught-me-activity-7394454717252263937-TlzU)
[4](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/index.html)
[5](https://devsdata.com/resumes/airflow/airflow-consultant/)
[6](https://www.alooba.com/skills/tools/workflow-management/airflow/)
[7](https://avonshire.co.uk/airflow/)
[8](https://voltagecontrol.com/articles/consulting-skills-for-success-master-the-core-beyond/)
