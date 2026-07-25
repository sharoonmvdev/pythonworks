"""
create a simple crud application of CalorieTracker application
it should have {id,title,meal_type,calorie}
add_foodlog()
list_foodlog()
retrieve_foodlog()
update_foodlog()
destroy_foodlog()

add=> post =>create
list=> get
detail=> retrieve
update=> put
remove=> delete

"""

class CalorieTracker:

    def __init__(self):

        self.foodlogs = []

    def post(self,**kwargs):

        self.foodlogs.append(kwargs)

        print("food log added succesfully...")

    def lget(self):

        print(self.foodlogs)

    def retrieve(self,id = None):

        retrieve = [m   for m in self.foodlogs  if m["id"]==id][0]

        print(retrieve)

    def put(self,id=None,**kwargs):

        food = [m   for m in self.foodlogs  if m["id"]==id][0]

        food.update(kwargs)

        print("food has been updated")

    def delete(self,id=None):

        food= [m   for m in self.foodlogs  if m["id"]==id][0]

        self.foodlogs.remove(food)

        print("Food has been deleted")







        







