
movies = {
    "kgf":10,
    "arm":9,
    "abcd":7,
    "bahubali":9,
    "vaazha 2":7

}

# display movies rating>8
#["kgf","arm","bahubali"]

movie_filter = [k   for k,v in movies.items()    if v>8]

print(movie_filter) 




#nested colllection

menu_items=[
    {"name":"tea", "price":15, "category":"veg"},
    {"name":"coffe", "price":25, "category":"veg"},
    {"name":"dosa", "price":25, "category":"veg"},
    {"name":"chicken curry", "price":90, "category":"non veg"},
    
]

print(menu_items)