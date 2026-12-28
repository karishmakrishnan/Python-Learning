# Q6. Valid Parentheses
# Stack | Medium
# Return True if all brackets are correctly balanced, otherwise False.
# Sample input / schema
# s = "{[()]}"
# s2 = "{[(])}"
# Expected result / success criteria
# True for s; False for s2
# # 
# s = "{[()]}"
# s2 = "{[(])}"

# open_barcket = ['[','{','(']
# closed_bracket = [']','}',')']


def bracket_check(s):
    stack = []
    open_barcket = ['[','{','(']
    closed_bracket = [']','}',')']
    is_valid = True
    for char in s:
        if char in open_barcket:
            stack.append(char)
        elif not stack and char in closed_bracket:
            is_valid = False
            return is_valid
        elif stack and char in closed_bracket:
            if char == ')' and stack[-1] == '(' or char == ']' and stack[-1] == '[' or char == '}' and stack[-1] == '{':
                stack.pop()
            else:
                is_valid = False
                return is_valid

    if stack:
        print("Not valid parenthesis")
        is_valid = False
        return is_valid 
    else:
        print("Valid parenthesis")
        is_valid = True
        return is_valid


# valid_backet = bracket_check(s2)
# print(valid_backet)
s = "{[()]}"
s2 = "{[(])}"
s3 = "{}()[]"
valid_backet = bracket_check(s2)
print(valid_backet)