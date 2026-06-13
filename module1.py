# a = 1000*(1.07)**n

# for loop for years 0-30
for i in range(0, 30):
    print(1000*(1.07)**i)

# assign variable to calculate amount after 10 years
j = 10

# assign variable to calculate amount after 20 years
k = 20

# assign variable to calculate amount after 30 years
l = 30

# print amounts
print("You will have","$",round((1000*(1.07)**j),2),"after 10 years")
print("You will have","$",round((1000*(1.07)**k),2),"after 20 years")
print("You will have","$",round((1000*(1.07)**l),2),"after 30 years")

