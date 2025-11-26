#bubble sorts standard algorithm
#input a list of items
items = [2, 5, 3, 9, 1]
#the length of the list
n = len(items)-1
for x in range (0, n):
    #use index in stes of 0, 1
    #use 2 definitive loops to sort the list
    for index in range(0, n):
        if (items[index] > items[index+1]):
            #swap first and second item in the list
            items[index], items[index+1] = items[index+1], items[index]
print(items)
