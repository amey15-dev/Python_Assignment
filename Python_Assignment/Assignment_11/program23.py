def CheckPalindrome(A):
    original = A
    rev = 0

    while A > 0:
        digit = A % 10
        rev = rev * 10 + digit
        A = A // 10

    if original == rev:
        return True
    else:
        return False


def main():
    No = int(input("Enter the number :"))
    Answer = CheckPalindrome(No)

    if Answer == True:
        print("Palindrome")
    else:
        print("Not a Palindrome")


if __name__ == "__main__":
    main()