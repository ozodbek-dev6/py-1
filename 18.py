A = int(input("a soni kiriting: "))

if A % 2 != 0 and (100 <= A <= 999 or -999 <= A <= -100):
    print("Shart bajarildi")
else:
    print("Shart bajarilmadi")