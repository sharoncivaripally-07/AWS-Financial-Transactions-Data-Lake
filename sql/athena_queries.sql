
-- AWS Athena Query 1: Total transaction count
SELECT COUNT(*) AS total_transactions
FROM "financial_transactions_db"."raw";


-- AWS Athena Query 2: Total amount by currency
SELECT
    currency,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount
FROM "financial_transactions_db"."raw"
GROUP BY currency;


-- AWS Athena Query 3: Transaction analysis by type
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount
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
