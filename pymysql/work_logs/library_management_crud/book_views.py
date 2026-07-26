from mysql.connector import connect

class Book():

    def __init__(self):

        self.connection = connect(

            user = "root",
            host = "localhost",
            password = "Password@123",
            database = "library_db"

        )

    def get(self):

        self.cursor = self.connection.cursor()

        query = "select * from book"

        self.cursor.execute(query)

        record = self.cursor.fetchall()

        print(record)

    def post(self,**kwargs):

        print(kwargs)

        self.cursor = self.connection.cursor()

        query = "insert into book(title,author,genre,isbn,price) values (%s,%s,%s,%s,%s)"

        values = [v  for v in kwargs.values()]

        self.cursor.execute(query,values)

        self.connection.commit()

        print("record inserted")

    def retrieve(self,id =None):

        self.cursor = self.connection.cursor()

        query = "select * from book where id = %s"

        values = (id,)

        self.cursor.execute(query,values)

        records = self.cursor.fetchone()

        print(records)

    def delete(self,id = None):

        self.cursor = self.connection.cursor()

        query = "delete from book where id = %s"

        values = (id,)

        self.cursor.execute(query,values)

        self.connection.commit()

        print("record deleted")

    def put(self,id = None,**kwargs):

        self.cursor = self.connection.cursor()

        place_holder = ""

        for k in kwargs.keys():

            place_holder += k+ "= %s,"

        place_holder = place_holder.rstrip(",")

        query = f"update book set {place_holder} where id = %s"

        values = [v  for v in kwargs.values()]

        values.append(id)

        self.cursor.execute(query,values)

        self.connection.commit()

        print("recorded added")

book_instance = Book()

book_instance.get()

