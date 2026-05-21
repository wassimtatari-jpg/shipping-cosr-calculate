package_weight=float(input("Enter package weight (K.G ) : " ))
destination=input("Enter the Destination (domestic\international) :")
delivery=input("Express dilvery (yes/no) :")
domestic_price=5
international_price=10
if destination=="domestic":
    total=domestic_price*package_weight
    print("Shipping cost : ",total)
else:
    total=international_price*package_weight
    print("Shipping cost :",total)










