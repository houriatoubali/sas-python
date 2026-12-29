prix = float(input("Prix au compteur : "))
heure = int(input("Heure (0 à 23) : "))
if prix < 0 or heure < 0 or heure > 23:
    print("ERROR")
elif heure >= 20 or heure < 6 : 
    print(f"Prix À payer : {prix*1.5:.2f} DH")
else:
    print(f"Prix À payer : {prix:.2f} DH")