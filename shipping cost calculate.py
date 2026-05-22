package_weight=float(input("Enter package weight (K.G ) : " ))
destination=input("Enter the Destination (domestic\international) :").lower()
delivery=input("Express dilvery (yes/no) :").lower()
domestic_price=5
international_price=10
if destination=="domestic":
    total=domestic_price*package_weight
else:
    total=international_price*package_weight
if delivery=="yes":
    total=total*1.5
    print("%50 Add to shipping cost. Total : ",total)
else:
    print("The delivery was normal")
if package_weight>10:
    total=total*0.85
    print("15% discount Aplied")
print("Shipping cost : ",total)





















