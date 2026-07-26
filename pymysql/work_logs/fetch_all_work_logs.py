from mysql.connector import connect

# step1 establish connection

connection = connect(

    host = "localhost",
    user = "root",
    password = "Password@123",
    database = "trainer_log_db"


)

# print(connection)

# step2 create a cursor object

cursor = connection.cursor()

# step3 query

query = "select * from work_logs"

# execute the query

cursor.execute(query)

rows = cursor.fetchall()

print(rows)