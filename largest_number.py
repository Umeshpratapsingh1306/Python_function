
l= list(map(int, input("enter 3 numbers :- ").split()))
def largest(l):

    large = l[0]

    for i in l:
        if i >large:
            large = i
    
    print("largest number is :- ",large)



largest(l) 