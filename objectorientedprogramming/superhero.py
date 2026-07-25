
class SuperHero:

    name:str
    powers:str
    universe:str

    def __init__(self,name,powers,universe):

        self.name=name
        self.powers=powers
        self.universe=universe

    def display_attr(self):

        print(f"name: {self.name} super powers: {self.powers} universe: {self.universe}")

hero_instance = SuperHero("minnalmurali","run","basil")

hero_instance.display_attr()