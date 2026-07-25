class Student:

    name:str
    roll_no:int
    course:str

    def set_attr(self,name,roll,course):

        self.name = name

        self.roll_no = roll

        self.course = course

    def display_attr(self):

        print(self.name,self.roll_no,self.course)

student_instance = Student()

student_instance2 = Student()

student_instance.set_attr("Rohan","20","bca")

student_instance2.set_attr("Kichu","33","mba")

student_instance.display_attr()

student_instance2.display_attr()


#constructor
#used to initialize attributes
#automatically ivoked using object creation

#java=> same as the class name
#javascript=> constructor
#python=> __init__




