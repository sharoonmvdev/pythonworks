"""
*   *   *   *   *   *
*   *               *
*       *           *
*           *       *
*               *   *
*   *   *   *   *   *

create a table of this and find similarities

"""

for raw in range(1,7):

    for col in range(1,7):

        if raw ==1 or raw ==6 or col == 1 or col == 6 or raw == col:

            print("*",end = "\t")

        else:

            print(" ",end = "\t")

    print()




"""
*   *   *   *   *   *
*   *           *   *
*       *   *       *
*       *   *   *   *
*   *           *   *
*   *   *   *   *   *


"""

for row in range(1,7):

    for col in range(1,7):

        if row == 1 or row == 6 or col == 1 or col == 6 or row + col == 7 or row==col:

            print("*",end = "\t")

        else:

            print(" ",end = "\t")

    print()

