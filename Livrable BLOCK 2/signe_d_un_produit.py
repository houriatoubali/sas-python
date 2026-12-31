number1 = float(input("1st number : "))
number2 = float(input("2nd number : "))
if number1>0 and number2>0 or number1<0 and number2<0 :
    print("Positive product")
elif number1==0 or number2==0 : 
    print("Zero product")
else:
    print("Negative product")

