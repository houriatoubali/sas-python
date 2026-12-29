#La notion · Conditions
number = int(input("number: "))
if number %2==0:
    print("pair")
else:
    print("impair")

note = float(input("note: "))
if note >= 10:
    print("Passable") #16 gave "Passable" : this condition >= 10 is true
elif note >= 14:
    print("bien") #Bcs this condition came 2nd Python didn't read it

print(note >= 0 and note <= 20) #(1)any number between 0 and 20 will give true
print(note < 0 or note > 20) #(2)if one condition here is met then its true 
#otherwise its false

