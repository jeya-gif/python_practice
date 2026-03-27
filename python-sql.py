import pyodbc
# Connection details
server = 'MIRAL\SQLEXPRESS'   #server name
database = 'MyDatabase'  #database name
# Create connection
conn = pyodbc.connect(
    'DRIVER={SQL Server};'
    f'SERVER={server};'
    f'DATABASE={database};'
    'Trusted_Connection=yes;'
)
cursor = conn.cursor()
#user input
name = input("Enter student name: ")
age = int(input("Enter age: "))
department = input("Enter department: ")
#Insert query
query = """
INSERT INTO Students (Name, Age, Department)
VALUES (?, ?, ?)
"""
cursor.execute(query, (name, age, department))
conn.commit()
print("Data inserted successfully!")

# Close connection
cursor.close()
conn.close()

#query2 = "SELECT * FROM Students"
#cursor.execute(query2)
#rows = cursor.fetchall()
#for row in rows:
 #   print(row)