# AWS Financial Transactions Data Lake

## Project Overview

This project demonstrates an end-to-end financial transaction data processing pipeline using Python, Pandas, and Parquet.

The pipeline processes raw financial transaction data, performs data cleaning and validation, separates valid and rejected records, and stores the processed data in structured formats for analytics.

## Project Objectives

- Build a Python-based ETL pipeline.
- Process raw financial transaction data.
- Perform data quality checks.
- Identify and remove duplicate records.
- Separate valid and rejected transactions.
- Store clean data in Parquet format.

## Technologies Used

- Python 3
- Pandas
- PyArrow
- CSV
- Apache Parquet
- Git and GitHub

## Project Architecture

```text
Raw Financial Data (CSV)
          |
          v
    Python ETL Pipeline
          |
          v
   Data Cleaning & Validation
          |
          v
     Data Quality Checks
          |
       /     \
      v       v
 Valid Data  Rejected Data
      |       |
      v       v
  Parquet     CSV
```
![Project Architecture](./project-architecture.png)

## Data Processing Results

The pipeline processed 1,000 financial transaction records.

| Metric | Result |
|---|---:|
| Total records received | 1,000 |
| Valid records | 942 |
| Rejected records | 58 |

## Data Quality Checks

The pipeline performs the following checks:

- Validates missing values.
- Checks transaction amount values.
- Validates timestamp formats.
- Identifies duplicate records.
- Separates invalid records for review.

## Project Structure

```text
AWS-Financial-Transactions-Data-Lake/
│
├── data/
│   ├── raw/
│   │   └── financial_transactions.csv
│   │
│   └── processed/
│       ├── clean_transactions.parquet
│       └── rejected_transactions.csv
│
├── src/
│   └── transformation/
│       └── clean_transactions.py
│
├── generate_data.py
├── data-quality-rules.md
├── README.md
└── .gitignore
```

## How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/sharoncivaripally-07/AWS-Financial-Transactions-Data-Lake.git
```

2. Navigate to the project folder:

```bash
cd AWS-Financial-Transactions-Data-Lake
```

3. Install dependencies:

```bash
pip install pandas pyarrow
```

4. Run the ETL pipeline:

```bash
python3 src/transformation/clean_transactions.py
```

## Future Enhancements

- Integrate AWS S3 for cloud storage.
- Use AWS Glue for scalable ETL processing.
- Query processed data using Amazon Athena.
- Add automated data quality testing.
- Implement workflow orchestration using AWS Step Functions.

## Author

**Sharon Civaripally**

Data Engineer | Python | SQL | AWS | ETL | Data Pipelines


## AWS Cloud Implementation

This project includes an AWS-based financial transactions data lake implementation.

### AWS Services Used

- **Amazon S3:** Stores raw financial transaction data.
- **AWS Glue:** Crawls the raw CSV data and discovers its schema.
- **AWS Glue Data Catalog:** Stores the database and table metadata.
- **Amazon Athena:** Runs SQL queries directly against transaction data stored in S3.

### Data Lake Structure

```text
Amazon S3
└── sharon-financial-transactions-data-lake-2026
    ├── raw/
    │   └── financial_transactions.csv
    ├── processed/
    └── rejected/
```

### Athena SQL Analysis

Five SQL queries were executed successfully using Amazon Athena:

1. Total transaction count: 1,000
2. Total transaction amount: $42,145.59
3. Transaction analysis by type
4. Transaction analysis by status
5. Fraud flag analysis: 15 flagged transactions

### AWS Data Discovery

AWS Glue crawler successfully discovered the raw CSV dataset and created a table in the `financial_transactions_db` database.

The resulting Glue table contains 14 columns.

### Project Outcome

Successfully integrated Amazon S3, AWS Glue, and Amazon Athena to demonstrate cloud-based data storage, metadata discovery, and SQL analytics.

## AWS Cloud Implementation

This project was extended into an AWS-based financial transactions data lake using Amazon S3, AWS Glue, and Amazon Athena.

### AWS Architecture and Workflow

1. **Amazon S3:** Stored raw financial transaction CSV data in the `raw/` folder.
2. **AWS Glue Data Catalog:** Created the `financial_transactions_db` database.
3. **AWS Glue Crawler:** Crawled the raw CSV data and created the `raw` table.
4. **AWS Glue Studio:** Built a visual ETL job to read CSV data, transform it, and convert it into Parquet format.
5. **Amazon S3:** Stored processed Parquet output in the `processed/` folder.
6. **AWS Glue Crawler:** Created the `processed_processed` table for the Parquet dataset.
7. **Amazon Athena:** Executed SQL queries against the raw and processed datasets.

### Data Validation Results

| Validation | Result |
|---|---:|
| Raw CSV records | 1,000 |
| Processed Parquet records | 1,000 |
| Null transaction IDs | 0 |
| Duplicate transaction IDs | 0 |
| Invalid amounts | 0 |
| Zero amounts | 0 |
| Negative amounts | 36 (refund transactions) |

### Business Analytics

Athena queries were used to analyze:

- Transaction volumes and amounts by transaction type.
- Fraud-flagged versus non-flagged transactions.
- Transaction status distribution (settled, pending, reversed).
- Data quality and record reconciliation.

### AWS Services and Technologies

- Amazon S3
- AWS Glue Studio
- AWS Glue Crawlers
- AWS Glue Data Catalog
- Amazon Athena
- SQL
- Apache Parquet

---

## AWS Project Screenshots

### 1. AWS Glue ETL Job
![AWS Glue Success](screenshots/aws_glue_success.png)

### 2. Amazon S3 Data Lake
![Amazon S3 Storage](screenshots/aws_s3_data_lake.png)

### 3. Amazon Athena Query Results
![Athena Query Results](screenshots/aws_athena_query_results.png)

## AWS Architecture

See the complete [AWS Architecture Diagram](architecture/aws_architecture.md).