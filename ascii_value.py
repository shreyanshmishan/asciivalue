
print(ord('6'))     
print(ord('H'))
print(ord('0'))
print(ord('i'))
print(chr(68))      
print(chr(100))
char = input("Enter a single character: ")
if type(char) is str and len(char)==1:
    print("valid input")
else:
    print("Please enter exactly one")
ascii_val = ord(char)
print(f"Character: {char}")
print(f"ASCII Value: {ascii_val}")
if ascii_val >= 65 and ascii_val <= 90:
    print("Type: Uppercase Letter")
elif ascii_val >= 97 and ascii_val <= 122:
    print("Type: Lowercase Letter")
elif ascii_val >= 48 and ascii_val <= 57:
    print("Type: Digit")
elif ascii_val == 32:
    print("Type: Space")
else:
    print("Type: Special Character")
