# Q07. Top K frequent error codes
# Difficulty: Medium  |  Python 3
# Given codes=[500,404,500,403,404,500], k=2, return [500,404], 
# sorted by frequency descending and then code ascending for ties. Handle k=0 and k>unique codes.



# result = []

def frequent_error(error_list,k):
    frequency = {}
    result = []
    for error in error_list:
        if error not in frequency:
            frequency[error] = 1
        else:
            frequency[error] += 1
    # print(frequency)
    # for error in frequency:
    #     if frequency[error] >= k:
    #         result.append(error)
    # return result
    sorted_codes = sorted(
        frequency,
        key=lambda error: (-frequency[error], error)
    )
    print(sorted_codes)
    for error in sorted_codes[:k]:
        result.append(error)
    return result
codes=[500,404,500,403,404,500]
k = 2

print(f"The {k} frequent error in codes: ", frequent_error(codes,k))