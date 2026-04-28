def areaAndPeriOfCircle(radius):
    return 3.14*(radius**2),2*3.14*radius

print(areaAndPeriOfCircle(3))
# area = areaAndPeriOfCircle(3)[0]
# print(area)
# perimeter = areaAndPeriOfCircle(3)[1]
# print(perimeter)


area,circumference = areaAndPeriOfCircle(3)

print(area)
print(circumference)