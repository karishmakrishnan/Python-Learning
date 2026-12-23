# how to define a class
# class id a blueprint od a record
class class_name:
    pass

class Database:
    pass

# object is an instance of a class
# attributes ?? Are the variable declare inside a class, that define its feature
# method ?? Are function inside a class and it define the behaviour or action
# __int()__ special method in python called when we create an object and it will initialise the the object attributes

db1 = Database()
db2 = Database()

class Employee:
    def __init__(self, name, dept):
        self.name = name
        self.dept = dept
    def output(self):
        print("Employee name: ", self.name)
        print("Employee Department: ", self.dept)

# initializing the object
emp1 =Employee("Karishma", "IT")
emp2 = Employee("Krishna", "HR")

emp1.output()
emp2.output()


