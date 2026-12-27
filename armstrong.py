n=int(input("Enter the number:"))
original=n
count=len(str(n))
temp=n
sum=0

while temp>0:
  digit=temp%10
  sum=sum+digit**count
  temp=temp//10
  
if(sum==original):
    print("It is an armstrong number")
else:
    print("It is not an armstrong number")
   
