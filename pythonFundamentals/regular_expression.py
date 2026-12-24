import re

text = "I'm learning python 45 in 2027"

result = re.search("2027",text)
print(result)
print(text[23:27])

# group() --> group the matching text

print(result.group())

result = re.search(r"\d",text) #\d matches 0-9 digit
print(result.group())
result = re.search(r"\d+", text) #\d+ means one or more #find the first occurance of integer \d{2} ->2 digit, \d{4} - > 4 digit
print(result.group())

result = re.search(r"\d{2}", text)
print(result.group())
result = re.search(r"\d{4}", text)
print(result.group())

text = "Customer_101"

result = re.search(r"\w+", text)

print(result.group())
result = re.search(r"\w", text)

print(result.group())

# re.search() --> first occurance
# re.findall() --> return list of string with the matches

text = "Orders: 101, 202, 303, 404"

result = re.findall(r"\d+", text)

print(result)
# re.sub(pattern, replacement, string) replace a text mattching the pattern 

customer_id = "CUST-@#1025"

cleaned = re.sub(r"[^a-zA-Z0-9]", "", customer_id)

print(cleaned)
# \d -  digit \D- nondigit
# re.split() - > split the given string as per the matching pattern

data = "Karishma, Rahul; Priya|Amit"

result = re.split(r"[,;|]", data)

print(result)
