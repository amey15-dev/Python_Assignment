Largest = lambda A, B, C: A if A >= B and A >= C else (B if B >= C else C)

value1 = int(input("Enter number 1 :"))
value2 = int(input("Enter number 2 :"))
value3 = int(input("Enter number 3 :"))
Ans = Largest(value1, value2, value3)

print("Largest number is :",Ans)