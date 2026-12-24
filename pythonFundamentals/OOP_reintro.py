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



# inheritance
# if one class wante to use another class methods and attributes, then using inheritance we can do that
# parent class and child class will be generated as per this
class SQL_Server:
    def __init__(self, server_name):
        self.server_name = server_name

    def display(self):
        print("Server name is : ", self.server_name)

class Database(SQL_Server):
    def __init__(self, server_name, database_name):
        super().__init__(server_name)
        self.database_name = database_name
        self.name = server_name

    def db_details(self):
        print("The Database name: ", self.database_name)


db_new = Database("sql-cus-prod","HRDatabase")

db_new.display() #print the server name using the methos in SQL_server class
db_new.db_details()
db_new.name = "sql-eus-prd"
# db_new.display()
print(db_new.server_name)

# Lesson 7: Method Overriding

class SQLs:
    def __init__(self):
        pass
    def backup(self): # method name is same as 
        print("Server backup started")
class Dbs(SQLs):
    def __init__(self):
        pass
    def backup(self): # The child's implementation overrides the inherited parent method.
        print("Database backup started")

db1 = Dbs()
db1.backup()

# using super to access the parent method 

class Databases(SQLs):
    def __init__(self):
        pass
    def backup(self):
        super().backup()
        print("The database backup from my chils class")

db3 = Databases()
db3.backup()

# polymorphism
# Polymorphism means one interface, multiple forms of behavior.

class SQLServer:

    def connect(self):
        print("Connecting to SQL Server")


class AzureSQL:

    def connect(self):
        print("Connecting to Azure SQL")


db1 = SQLServer()
db2 = AzureSQL()

db1.connect()
db2.connect()

databases = [SQLServer(), AzureSQL()]

for db in databases:
    db.connect()

# abstraction
#Abstraction means exposing essential functionality while hiding unnecessary implementation details.
print("-----------------Abstraction---------------")
from abc import ABC, abstractmethod


class Database(ABC): # abstract base class

    @abstractmethod # this define the cincreet subclasses should inherit this class
    def connect(self):
        # pass
        print("Abstract Method")


class SQLServer(Database):

    def connect(self):
        print("Connecting to SQL Server")
        # pass


class AzureSQL(Database):

    def connect(self):
        print("Connecting to Azure SQL")

#

db1 = SQLServer()
db2 = AzureSQL()

db1.connect()
db2.connect()
# db = Database()


# instance variable and class variable
class Database:
    server = "SQLServer01"

db1 = Database()
db2 = Database()

db1.server = "AzureSQL01"

print(db1.server)
print(db2.server)
print(Database.server)

# class methods
class Database:

    server = "SQLServer01"

    @classmethod
    def change_server(cls, new_server):
        cls.server = new_server


db1 = Database()
db2 = Database()

print(db1.server)
print(db2.server)

Database.change_server("AzureSQL01")

print(db1.server)
print(db2.server)
print(db1)

# static methods
class Database:

    @staticmethod
    def validate_size(size):

        if size >= 0:
            return True
        else:
            return False


print(Database.validate_size(100))
print(Database.validate_size(-50))

# What are Magic Methods?

# Magic methods are special methods in Python whose names begin and end with double underscores.

# They're also called dunder methods.

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


emp1 = Employee("Karishma", 50000)

print(emp1)