n=int(input("Enter the number:"))
temp=n
original=n
sum=0

while temp > 0:
  digit=temp % 10
  
  fact=1
  for i in range(1, digit+1):
   fact=fact*i
  sum=sum+fact

  temp=temp//10

if(sum==original):
 print("Strong number")
else:
  print("Not strong number")
