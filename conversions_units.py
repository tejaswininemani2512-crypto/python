meter=1
centimeter=100
ch=0
while ch!=3:
  print("1:meter=centimeter")
  print("2:centimeter=mater")
  print("3:exit")
  ch=int(input("Enter the choice:"))

  if ch==1:
      result=meter*centimeter
      print(result)
  elif ch==2:
      result=centimeter/100
      print(result)
  elif ch==3:
      print("exit")
  else:
      print("invalid choice")
