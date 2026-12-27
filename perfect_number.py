n=int(input("Enter the number:"))
original=n
sum=0
count=0
for i in range(1 , n):
  if(n % i==0):
   count +=1
   print("The factor of n is:",i)
   sum=sum+i

if(sum==original):
 print("The number is perfect")
else:
  print("The number is not perfect")
