
-- AWS Athena Query 1: Total raw transaction count
SELECT COUNT(*) AS total_transactions
FROM "financial_transactions_db"."raw";


-- AWS Athena Query 2: Total amount by currency
SELECT
    currency,
    COUNT(*) AS transaction_count,
    ROUND(SUM(TRY_CAST(amount AS DOUBLE)), 2) AS total_amount
FROM "financial_transactions_db"."raw"
GROUP BY currency;


-- AWS Athena Query 3: Transaction analysis by type
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(TRY_CAST(amount AS DOUBLE)), 2) AS total_amount
FROM "financial_transactions_db"."raw"
GROUP BY transaction_type
ORDER BY transaction_count DESC;


-- AWS Athena Query 4: Transaction analysis by status
SELECT
    status,
    COUNT(*) AS transaction_count
FROM "financial_transactions_db"."raw"
GROUP BY status
ORDER BY transaction_count DESC;


-- AWS Athena Query 5: Fraud flag analysis
SELECT
    fraud_flag,
    COUNT(*) AS transaction_count
FROM "financial_transactions_db"."raw"
GROUP BY fraud_flag
ORDER BY fraud_flag;


-- AWS Athena Query 6: Raw vs Processed record reconciliation
SELECT
    (SELECT COUNT(*)
     FROM "financial_transactions_db"."raw") AS raw_records,
    (SELECT COUNT(*)
     FROM "financial_transactions_db"."processed_processed") AS processed_records;


-- AWS Athena Query 7: Processed data quality checks
SELECT
    COUNT(*) AS total_records,
    COUNT(transaction_id) AS non_null_transaction_ids,
    COUNT(*) - COUNT(transaction_id) AS null_transaction_ids,
    COUNT(DISTINCT transaction_id) AS unique_transaction_ids,
    COUNT(*) - COUNT(DISTINCT transaction_id) AS duplicate_records
FROM "financial_transactions_db"."processed_processed";


-- AWS Athena Query 8: Invalid, zero, and negative amounts
SELECT
    COUNT(*) AS total_records,
    SUM(CASE
        WHEN amount IS NOT NULL
         AND TRY_CAST(amount AS DOUBLE) IS NULL
        THEN 1 ELSE 0
    END) AS invalid_amounts,
    SUM(CASE
        WHEN TRY_CAST(amount AS DOUBLE) = 0
        THEN 1 ELSE 0
    END) AS zero_amounts,
    SUM(CASE
        WHEN TRY_CAST(amount AS DOUBLE) < 0
        THEN 1 ELSE 0
    END) AS negative_amounts
FROM "financial_transactions_db"."processed_processed";
