tax = 12.5 / 100
price = 100.50
T = price * tax
B = price + T 
print(B)
print(round(B,2))

print('spam eggs')
print("Paris rabbit got your back :)! Yay!")

print('doesn\'t')
print("doesn't")

s = 'First line.\nSecond line.'
print(s)

print("سلام حرية")
print(3+1)
print("3+1")

print("""\
Usage: thingy [OPTIONS]
     -h                        Display this usage message
""")

print('Py' 'thon')
print(3*'Py'+'thon')

print('Put several strings within parentheses '
     'to have them joined together.')

prefix= "Py"
print(prefix + 'thon')

print('Python'[0])
print('Python'[3])
print('Python'[-2])
print('Python'[3:])
print('Python'[:4]+'Python'[4:])
print('Python'[:4]+'Python'[0:])
print('Python'[:44])
print('Python'[44:])

M='supercalifragilisticexpialidocious'
print(len(M))

print(type(2.5))

squares = [1, 4, 9, 16, 25]
print(squares)
print(squares[0])
print(squares[3:])
squares.append(7 ** 2)
print(squares)

rgb = ["Red", "Green", "Blue"]
print(rgb)
rgba = rgb
print(id(rgb) == id(rgba))
rgba.append("Alph")
print(rgba)
print(rgba[:])
correct_rgba = rgba[:]
correct_rgba[-1] = "Alpha"
print(correct_rgba)

