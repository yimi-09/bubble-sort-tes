#bubble sorts using a while loop
items  = [2, 5, 3, 9, 1]
n = len(items)-1
swapped = True
#can be swapped infinite number of time until sorted
while (swapped):
    swapped = False
    for index in range (0, n):
        if (items[index] > items[index+1]):
            #swap the first and secont item in the list
            items[index], items[index+1] = items[index+1], items[index]

            swapped = True

print(items)
