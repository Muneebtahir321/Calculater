# Calculater project 
num_1 = float(input("Enter first   number : "))
num_2 = float(input("Enter 2nd  number : "))
print ("+ Adition")
print ("- Subtraction")
print ("/ devision")
print ("* multiplication")

chose = input("Chose opretion: ")
if chose == '+':
    print (num_1 + num_2 )
elif chose == "-":
    print(num_1 - num_2)
elif chose == "/":
    print(num_1 / num_2)
elif chose == "*":
    print(num_1 * num_2)