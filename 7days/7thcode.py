#wap for check palidrome no
def palindrome(n):
    temp = n
    rev = 0

    while n > 0:
        rem = n % 10
        rev = rev * 10 + rem
        n = n // 10

    if temp == rev:
        print("Palindrome number")
    else:
        print("Not a palindrome number")


num = int(input("Enter any number: "))
palindrome(num) 
 


  
 