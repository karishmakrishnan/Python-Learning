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