#wap for reverse of any digit no
def reverse(n):
    rev = 0

    while n > 0:
        rem = n % 10
        rev = rev * 10 + rem
        n = n // 10

    print("Reverse number =", rev)


num = int(input("Enter any number: "))
reverse(num)