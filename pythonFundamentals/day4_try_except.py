# raise keyword in error handing
def validate_records(source, target):

    if source < 0 or target < 0:
        raise ValueError("Invalid record count")

    return "Validation successful"

try:
    result = validate_records(5000, 5000)
    print(result)

except ValueError as error:
    print(error)

finally:
    print("Validation finished")
# try except with else and finally 
try:
    source_count = 10000
    target_count = 0

    result = source_count / target_count
    print(result)

except ZeroDivisionError:
    print("Target count cannot be zero")

else:
    print("Validation completed successfully")

finally:
    print("Validation process finished")