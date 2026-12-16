class Pipeline:

    def __init__(self, name, source):
        self.Name = name
        self.source = source

p1 = Pipeline("Customer_ETL", "SQLServer")
p2 = Pipeline("Orders_ETL", "AzureSQL")

p1.source = "Databricks"

print(p1.source)
print(p2.source)

# sider this example:

class Database:

    def connect(self):
        print("Connecting to database")

class AzureDatabase(Database):

    def display(self):
        print("Azure SQL Database")

db = AzureDatabase()

db.connect()
db.display()