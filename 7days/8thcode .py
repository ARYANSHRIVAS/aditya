#wap for check string palindrome or not  using function
def palindrome(s):
    rev = s[::-1]

    if s == rev:
        print("Palindrome string")
    else:
        print("Not a palindrome string")


str1 = input("Enter a string: ")
palindrome(str1)