
class Employee:

    name:str
    designation:str
    salary:int
    gender:str

    def set_attribut(self,name,designation,salary,gender):

        self.name = name
        self.designation = designation
        self.salary = salary
        self.gender = gender

    def display_attribute(self):

        print(self.name,self.designation,self.salary,self.gender)


emp1 = Employee()

emp2 = Employee()

emp1.set_attribut("rohan","qa","10000","male")

emp2.set_attribut("anal","develop","5000","male")

emp1.display_attribute()

emp2.display_attribute()
