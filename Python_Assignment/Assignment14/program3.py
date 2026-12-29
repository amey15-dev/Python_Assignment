Maximum = lambda A, B: A if A > B else B

value1 = int(input("Enter number 1 :"))
value2 = int(input("Enter number 2 :"))
Ans = Maximum(value1, value2)

print("Maximum number is :",Ans)