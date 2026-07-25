
# class
# object
# attribute
# method
# string is immutable

"""
string : seq of characters

str_obj = str()

class str:
    def lower(self)
    def upper(self)
    def casefold(self)
    def capitalize(self)
    def isalpha(self) return true if all characters are alphabet
    def isdigit(self) return true if all characters are digit
    def isalnum(self) return true if all characters are alphanumeric
    def index(self,substr) return index of first occurence of substring
    def find(self,substr)  return index of first occurence of substring
    def rfind(self,substr)
    def count(self,substr) return number of occurence of substring
    def strip(self)


"""

# object_name = classname()
# object_name.method_name()



company_name = "Luminar Technolab"

print(company_name.upper())   #string enn ulla class nte method ahn upper(objcet vechitt aa class angath ulla method call cheyyam)

print(company_name.lower())

print(company_name.casefold())   #covert to lowecase

print(company_name.capitalize())

print(company_name.isalpha()) #false verum because space use cheyyind nd

print(company_name.isdigit())

print(company_name.isalnum())


seq = "abc123"

print(seq.isalnum())  # returns true


text = "python programming"
#       012345678901234567
#                 1          ->9 kaznjhal pne 10 muthal anh

position = text.index("gram")

position = text.rfind("p")  #right side le p nte index return cheyyum

frequency = text.count("p")

print(position)

print(frequency)
