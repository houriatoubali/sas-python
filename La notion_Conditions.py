#if & else
age = int(input("age: "))
if age >= 18:
    print("majeur")
else:
    print("mineur")

#compare
print(5 == 5, 5 != 3)
print(18 >= 18, 18 > 18)

#elif
note = int(input("note: "))
if note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")

#Deux conditions à la fois
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)

#Tester autour du seuil
print(17 >= 18)
print(18 >= 18)
print(19 >= 18)
