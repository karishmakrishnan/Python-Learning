def log_execution(func):

    def wrapper():
        print("Before execution")
        func()
        print("After execution")

    return wrapper


@log_execution # decorator
def extract_data():
    print("Extracting data")


extract_data()


def log_execution(func):

    def wrapper(*args, **kwargs):

        print("ETL Started")

        result = func(*args, **kwargs)

        print("ETL Finished")

        # return result

    return wrapper


@log_execution
def load_records(table_name, count):

    print(f"Loading {count} records into {table_name}")

    return count


records_loaded = load_records("Customers", 500)

print("Total records:", records_loaded)


# ETL Started
# Loading 500 records into Customers
# ETL Finished