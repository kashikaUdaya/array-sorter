arrayData = [10,5,6,7,1,12,13,15,21,8,100]

# ascending
def bubbleSort(theArray):
    for x in range(len(theArray)):
        for y in range (len(theArray)-1):
            if theArray[y] > theArray[y+1]:
                temp = theArray[y]
                theArray[y]= theArray[y+1]
                theArray[y+1] = temp
bubbleSort(arrayData)
print(f" the ascending form of the array is {arrayData}")

# decending
def bubbleSort(theArray):
    for x in range(len(theArray)):
        for y in range (len(theArray)-1):
            if theArray[y] < theArray[y+1]:
                temp = theArray[y]
                theArray[y]= theArray[y+1]
                theArray[y+1] = temp
bubbleSort(arrayData)
print(f" the decending form of the array is {arrayData}")
