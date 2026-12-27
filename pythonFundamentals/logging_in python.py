import logging


logging.basicConfig(
    filename="customer_etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def process_customers(records):
    try:
        logging.info("Customer ETL started")

        processed = 0

        for record in records:
            processed += 1

        logging.info(f"Processed {processed} records")
        logging.info("Customer ETL completed successfully")

    except Exception:
        logging.exception("Customer ETL failed")
        raise