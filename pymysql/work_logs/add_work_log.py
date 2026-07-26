from mysql.connector import connect

connection = connect(

    host = "localhost",
    user = "root",
    password = "Password@123",
    database = "trainer_log_db"


)

cursor = connection.cursor()

query = "insert into work_logs (batch,topic,trainer) values (%s,%s,%s)"

values = ("djnago-python","python-mysql","sajay")

cursor.execute(query,values)

connection.commit()

print("record inserted")