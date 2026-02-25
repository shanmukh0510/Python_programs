def factorial_number():
    factorial = 1
    n= int(input("enter the number : "))
    for i in range(1,n+1):
        factorial = factorial * i
    print(factorial)
factorial_number()


