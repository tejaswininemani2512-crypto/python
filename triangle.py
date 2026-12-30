a=int(input("Enter the a:"))
b=int(input("Enter the b:"))
c=int(input("Enter the c:"))

if a + b> c and b+c>a and a+c>b:
   print("The triangle is a valid triangle")
   if a==b and b==c:
    print(" Equilateral triangle ")
   elif a==b or b==c or a==c:
     print("Isosceles triangle")
   else:
    print("Scalene triangle")
else:
    print("The trianle is not a valid triangle")
