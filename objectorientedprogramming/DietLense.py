
class DietLens:

    def __init__(self,name,age,height,weight,gender):

        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
        self.gender = gender
        self.food_log = list()

    def add_food_log(self,name=None,calories=None,meal_type=None):

        self.food_log.append({"name":name,"calories":calories,"meal_type":meal_type})

    def list_food_logs(self):

        print(self.food_log)

    def summary(self):

        all_calories = [log["calories"]     for log in self.food_log]

        print("total calories:",sum(all_calories))

        meal_summary = {}

        for log in self.food_log:

            calories = log["calories"]

            meal_type = log["meal_type"]

            if meal_type in meal_summary:

                meal_summary[meal_type]+=calories

            else:

                meal_summary[meal_type] = calories

        print("summary",meal_summary)


diet_lens_instance = DietLens("aravind",22,170,56,"male")

diet_lens_instance.add_food_log(name="puttu",calories=170,meal_type="breakfast")
diet_lens_instance.add_food_log(name="chappathi",calories=160,meal_type="dinner")
diet_lens_instance.add_food_log(name="chorr",calories=160,meal_type="lunch")
diet_lens_instance.add_food_log(name="pathiri",calories=170,meal_type="breakfast")

diet_lens_instance.list_food_logs()

diet_lens_instance.summary()




