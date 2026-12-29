# Type: int; str; float
print(type(12))
print(type("12"))
print(type(12.5))

#without int it's written twice; with int the equation works
number= input("write a number: ")
print(number*2)
number= int(input("write a number: "))
print(number*2)

#Give value to a and b 
a=1
b=2
a, b=b, a   #then switch
print(a,b)


