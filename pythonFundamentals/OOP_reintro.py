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
# Every time we create a new object, Python automatically calls __init__().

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


# encapsulation
# binds the attributes and methods inside the class and it will control how the data is accessed outside
# _size means the data is for internal use

class Database:

    def __init__(self, name, size):
        self.name = name
        self._size = size

    def update_size(self, new_size):

        if new_size >= 0:
            self._size = new_size
        else:
            print("Invalid size")

    def display_size(self):
        print(self._size)


db1 = Database("FinanceDB", 500)

db1.update_size(-100)

db1.display_size()