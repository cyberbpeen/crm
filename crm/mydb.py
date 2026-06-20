import mysql.connector

database = mysql.connector.connect(
    host='localhost',
    user='root',
    passwd='root'
)

# prepare a cursor object
curserObject = database.cursor()

# Create a database
curserObject.execute("CREATE DATABASE elderco")

print("All done!")