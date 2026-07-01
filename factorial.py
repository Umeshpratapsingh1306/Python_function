def factorial(n):
    ans = 1
    for i in range(1, n+1):
        ans = ans * i
    print(ans)


factorial(int(input("Enter the number :- ")))