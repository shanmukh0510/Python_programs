def febnocci():
    num1 = 1
    num2 = 2

    n= 10

    for i in range(num1,n+1):
        num3 = num1 + num2
        print(num3)
        num1 = num2
        num2 = num3
febnocci()

