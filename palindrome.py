n=int(input("Enter the number"))
temp=n
reverse=0
original=n
while temp> 0:
 digit=temp%10
 reverse=reverse*10+digit
 temp=temp//10
if(reverse==original):
 print("Palindrome")
else:
  print("no")
