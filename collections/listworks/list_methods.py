"""
class list:

   def append(self,object) #add object at end of the list

   def insert(self,index,element) add element at specified index

   def pop(self,index=-1) remove the element at specified index #index specify cheydhillel last element pop cheyyum eg:pop()

   def remove(self,element) remove first occurence of element

   def index(self,element) return index position of first occurence of element

   def count(self,element) return number of occurence of element

   def reverse(self)  reverses the list

   def sort(self,reverse=False) 

"""

orders = ["tea","coffee","juice","tea","dosa"]

orders.append("fried rice")

orders.insert(2,"idily")   #elemnt is inserted to 2nd index

orders.pop(0)

orders.remove("tea")

print(orders)



pos = orders.index("coffee")
print(pos)



frequency =orders.count("dosa")
print(frequency)



orders.reverse()
print(orders)



