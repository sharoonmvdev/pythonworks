
for row in range(1,5):

    for col in range(1,row+1):

        print("*",end = "\t")

    print()


"""
1
1   2
1   2   3
1   2   3   4
1   2   3   4   5
1   2   3   4   5   6


"""

for row in range(1,7):

    for col in range(1,row+1):

        print(col,end=("\t"))
    
    print()





"""
1   2   3   4   5   =>(5col)
1   2   3   4       =>(4col)
1   2   3           =>(3col)
1   2               =>(2col)
1                   =>(1col)


"""

for row in range(5,0,-1):

    for col in range(1,row+1):

        print(col,end="\t")

    print()

     