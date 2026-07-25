
class Movie:

    def set_attribute(self,title,director,language,genre):

        self.title = title

        self.director = director

        self.language = language

        self.genre = genre

    def display_attribute(self):

        print(self.title,self.director,self.language,self.genre)

m1 = Movie()
m2 = Movie()

m1.set_attribute("ARM","Lal","Malayalam","Fantasy")

m1.display_attribute()