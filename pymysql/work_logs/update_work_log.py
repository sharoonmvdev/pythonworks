from mysql.connector import connect

connection = connect(

    host = "localhost",
    user = "root",
    password = "Password@123",
    database = "trainer_log_db"


)

cursor = connection.cursor()

query = ("update work_logs set batch = %s where id = %s")

values = ("python-djgano april",2)

cursor.execute(query,values)

connection.commit()

print("record inserted")