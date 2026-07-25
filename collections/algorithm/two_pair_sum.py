#      i
#      0 1 2 3     i start from zeroth index and iterate upto 2nd index
arr = [2,3,4,5]
#      0 1 2 3     
#        j

target = 8

length = len(arr)-1  #3 ayond 0-2 index vare traverse cheyullu

for i in range(0,length):

    for j in range(i+1,length+1):

        cur_sum = arr[i] + arr[j]

        if cur_sum == target:

            print(arr[i],arr[j])







 



















