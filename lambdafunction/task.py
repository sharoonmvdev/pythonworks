
world_cup = [
    #country,win,apperance
    ["Brazil",5,23],
    ["Germany",4,21],
    ["Spain",1,17],
    ["Italy",4,18],
    ["Argentina",3,19],

]


print(sorted(world_cup,key=lambda lst:lst[1],reverse=True))

print(sorted(world_cup,key = lambda lst:lst[-1], reverse=True))

