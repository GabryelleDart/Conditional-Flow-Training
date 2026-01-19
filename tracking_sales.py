apples_sold=int(input("Enter the number of apples sold last month: "))
bananas_sold=int(input("Enter the number of bananas sold last month: "))
if apples_sold>bananas_sold:
    print("More apples have been sold")
elif bananas_sold>apples_sold:
    print("More bananas have been sold")
else:
    print("Both fruits have been sold equally")