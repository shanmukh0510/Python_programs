

def find_missing_numbers():
    num = [1, 2, 5, 101,7, 10]
    num = sorted(num)
    print(num)
    for i in range(num[0],num[-1]+1):
        if i not in num:
            print(i)
find_missing_numbers()

