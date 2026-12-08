# area-of-triangle
print("hii anjana..")
input(" enter your need:")
print ("ok i got it that you want to findout the area of the isosceles triangle")
print("in an isosceles trianle the two sidesare equal and one side is different")
print("so,now enter the values")
import math
side = float(input("Enter the length of the two equal sides: "))
base = float(input("Enter the length of the base: "))
if 2 * side > base:
    height = math.sqrt(side**2 - (base / 2)**2)
    area = 0.5 * base * height
    print("Area of the isosceles triangle:", round(area, 2))
else:
    print("Invalid triangle! The two equal sides combined must be longer than the base.")
