month_number=int(input("Enter the month number:"))
year=int(input("Enter the year:"))
match month_number:
  case 1|3|5|7|8|10|12:
    print("the number of days in this month is :31")
  case 4|6|9|11:
    print("the number of days in this month is :30")
  case 2:
    if year%400==0 or (year%4==0 and year%100!=0):
      print("no of days is 29")
    else:
      print("no of days is 28")
  case _:
    print("Invalid month")
