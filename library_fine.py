elayed_days=int(input("Enter the number of days delayed:"))
library_fine=0

if delayed_days<0:
 print("invalid input!!!")

elif  delayed_days>=6 and delayed_days<=10:
  library_fine=5*delayed_days
  print(library_fine)

elif  delayed_days>10:
  library_fine=10*delayed_days
  print(library_fine)

elif delayed_days==0:
 print("no fine!!!!!")
 print(library_fine)

elif delayed_days>=1 and delayed_days<=5:
  library_fine=2*delayed_days
  print(library_fine)


