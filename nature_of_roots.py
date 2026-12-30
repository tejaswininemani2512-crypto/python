a=int(input("Enter the coefficient"))
b=int(input("Enter the coefficient"))
c=int(input("Enter the coefficient"))
d=0
d=(b*b)-4*a*c
if d>0:
  print("roots are real and distinct")
elif d==0:
  print("roots are real and equal")
elif d<0:
  print("roots are imaginary")
  if a==0:
    print("it is not a quad eqn")
