
 #5 floor having 7 classroom each

for floor in range(1,6):

    for classroom in range(1,8):

        print("F",floor,"C",classroom,end=" ")

    print()




"""
print the following pattern

* * * * *
* * * * *
* * * * *
* * * * *


"""


for row in range(1,5): #no.of rows

    for col in range(1,6):  #no.of columns

        print("*",end = (" "))

    print()


"""
1   1   1   1
1   1   1   1
1   1   1   1

"""

for row in range(1,4):

    for col in range(1,5):

        print("1",end=(" "))

    print()




"""
1   1   1   1
2   2   2   2
3   3   3   3
4   4   4   4

"""

for row in range(1,5):

    for col in range(1,5):

        print(row,end="\t")

    print()


