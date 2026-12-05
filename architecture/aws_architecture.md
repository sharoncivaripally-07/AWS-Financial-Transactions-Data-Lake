
# AWS Financial Transactions Data Lake Architecture

```mermaid
flowchart TD
    A["Raw Financial Transactions CSV"] --> B["Amazon S3 - raw/"]
    B --> C["AWS Glue Crawler"]
    C --> D["AWS Glue Data Catalog - raw table"]
    B --> E["AWS Glue Studio ETL Job"]
    E --> F["CSV to Parquet Conversion"]
    F --> G["Amazon S3 - processed/"]
    G --> H["AWS Glue Processed Crawler"]
    H --> I["AWS Glue Data Catalog - processed_processed table"]
    D --> J["Amazon Athena"]
    I --> J
    J --> K["SQL Analytics and Data Validation"]
```
