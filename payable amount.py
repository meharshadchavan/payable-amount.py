  # Program to calculate the payable amount for the ten without 
#Functions

print("Enter values for the cylindrical part of the tent in metres\n")

h = float(input("Enter height of the cylindrical part:"))
r = float(input("Enter radius: "))

l = float(input("Enter the slant height of the conical part in metres : "))
csa_conical = 3.14*r*l  #Area of Conical part
csa_cylindrical = 2*3.14*r*h  #Area of cylindrical part

#cCAlculate area of canvas used for making the tent
canvas_area = csa_conical + csa_cylindrical
print("The total cost of canvas is",canvas_area,"m^2")
#Calculate cost of the canvas
unit_price = float(input("Enter the cost of l m^2 canvas: "))
total_cost = unit_price * canvas_area
print("The total cost of canvas = " ,total_cost)
#Add tax to the total cost to calculate net amount payable bye the 
#customer 
tax = 0.18 * total_cost
net_price = total_cost + tax
print("Net amount payable = ",net_price)


