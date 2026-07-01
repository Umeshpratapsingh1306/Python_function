l = [10,0,11]

def largest(l):
    large = l[0]
    for i in l:
        if i > large:
            large = i
    print(large)


largest(l)