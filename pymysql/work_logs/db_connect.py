
from mysql.connector import connect

# step1 establish connection

connection = connect(

    host = "localhost",
    user = "root",
    password = "Password@123",
    database = "trainer_log_db"


)

print(connection)