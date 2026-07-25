# class dict:

    #def keys(self)
    #def values(self) return all values
    #def items(self) return key,value


roman = {

    "I":1,
    "V":5,
    "X":10,
    "L":50
}

print(roman["I"])

roman["C"] = 100

roman["D"] = 500

roman["M"] = 1000

for k in roman:

    print(k,"=>",roman[k])





all_keys = roman.keys()      # return all keys

print(all_keys)

"""
for k in roman.keys():      #another way

    print(k)

"""


print("Values:")

for v in roman.values():    # return all values

    print(v)




print("key and value:")

for k,v in roman.items():

    print(k,v)



