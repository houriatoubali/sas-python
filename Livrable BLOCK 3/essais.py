for n in range(1, 4):
    print("tour", n)

#tour 1 total 1
#tour 2 total 2
#tour 3 total 3
total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)

n = 1
while n <= 3:
    n = n + 1 #if i removed this line in the next line i should select tab
print("n à la sortie :", n) #running it it will give me illimited n value"1" until i stop the program with ctrl+c

# 1
# 2
# 3
# 5
# 6
# 7
for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)

mot = input("Mot:")
while True :
    mot = input("Mot:")
    if mot == "stop" :
            break 
    print(mot)