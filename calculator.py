num1=int(input("Enter the num1:"))
num2=int(input("Enter the num2:"))
ch=input("Enter the choice:")
if ch== 'A' :

    sum=num1+num2
    print("the sum of num1 and num2 is:",sum)

elif ch == 'B' :
  
      sub=num1-num2
      print("The sub of num1 and num2 :", sub)

  
elif ch == 'C' :
  
        div=num1/num2
        print("The div of num1 and num2 is:",div)
    
elif ch == 'D' :
    
        mod=num1%num2
        print("The remainder of num1 and num2 is:",mod)
    
elif ch == 'E' :
      
          floor=num1//num2
          print("The floor function of num1 and num2 is:",floor)
      
elif 'ch == F':
      
          pow=num1**num2
          print("power of num1 to num2 is:",pow)

else:
  print("Invalid Choice")
      
