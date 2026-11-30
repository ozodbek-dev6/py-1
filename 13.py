A = int(input("A = "))

i = 2

while i < A:
    if A % i == 0:
        break
    i = i + 1

if A > 1 and i == A:
    print("Tub son")
else:
    print("Tub son emas")
