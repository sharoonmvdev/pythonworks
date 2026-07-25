  

trip = {
    "anal":2000,
    "aravind":1800,
    "aswin":2500,
    "jithish":750
}

trip["rohan"] = 500  # add new

trip["anal"] += 1000  #update the existing value

print(trip)


for k in trip:

    print(k,"=>",trip[k])


#total expense

total = 0

for k in trip:

    v = trip[k]    # v is value

    total += v

print("Total expense:",total)


