x=int(input("Enter the point x:"))
y=int(input("Enter the point y:"))

if x<0 and y<0:
  print("It lies in the first quad")
elif x<0 and y>0:
  print("It lies in the second quad")
elif x<0 and y<0:
  print("It lies in the third quad")
elif x>0 and y<0:
  print("It lies in the fourth quad")
elif x==0 and y==0:
  print("Origin")
