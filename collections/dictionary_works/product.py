# create a dictionary product with id,title,price,category
# display price
# display category
# display key with values
# update price
# add new key with value

product = {"id":100, "title":"medimix", "price":60, "category":"soap"}

print("Price of product:",product["price"])

print("Category of product:",product["category"])


for k in product:

    print(k,"=>",product[k])


product["price"] = 90  #update

print(product)


product["color"] = "Yellow" #add new

print(product)