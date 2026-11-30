x = int(input("x soni kiriiting: "))
y = int(input("y soni kiriting: "))

if x > 0 and y > 0:
    print("1-chorak")
elif x < 0 and y > 0:
    print("2-chorak")
elif x < 0 and y < 0:
    print("3-chorak")
elif x > 0 and y < 0:
    print("4-chorak")
else:
    print("Koordinata o'qida")