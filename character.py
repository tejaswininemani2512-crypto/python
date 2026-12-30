ch=input("Enter the character to be checked:")

if ch.isupper():
  print("Uppercase letters")

elif ch.islower():
 print("Lowercase letters")

elif ch.isdigit():
  print("Digits")

else:
  print("Special character")
