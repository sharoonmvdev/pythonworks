
class Mother:

    def dance(self):

        print("Mother dancing skill..")

class Father:

    def coding(self):

        print("father coding skills..")

class Child(Mother,Father):

    def sleeping(self):

        print("sleeping skill..")

child_instance = Child()

child_instance.sleeping()

child_instance.coding()

child_instance.dance()
