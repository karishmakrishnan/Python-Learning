
try:
    file = open('C:\\Users\\karishma.k.krishnan\\Desktop\\Python\\pythonFundamentals\\filehandling\\text.txt','r')
    data = file.read()
except FileNotFoundError:
    print("The file is not present in the mentioned path")
except SyntaxError:
    print("Please check the syntax error for the path in code")
except NameError:
    print("Please check id the variable is defined")
else:
    print("File is getting opened")
print(data)
file.close()