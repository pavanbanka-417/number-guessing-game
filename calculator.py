num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("Enter the operator:")




def calculator(num1 , operator, num2):
  if operator == "+":
    return(num1 + num2)
  elif operator == "-":
    return(num1 - num2)
  elif operator == "*":
    return(num1 * num2)
  elif operator == "/":
    return(num1 / num2)
  else :
    return("Invalid operator")
  
  



result = calculator(num1 , operator, num2)

print(result)