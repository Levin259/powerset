import math
def printpowerset(arr, setsize):
    Powersetsize=int(math.pow(2, setsize))
    for outer in range(Powersetsize):
        subset=[]
        for inner in range(setsize):
            if(outer& (1<<inner))>0:
                subset.append(arr[inner])
        print(subset)
size=int(input("Enter an array: "))
arr=[]
for i in range(size):
    n=int(input("Enter a number: "))
    arr.append(n)

printpowerset(arr, len(arr))
