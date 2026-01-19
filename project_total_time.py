activities=['A','B','C']
quantity=0
soma=0
for elements in activities:
    quantity=int(input(f'Report the quantity of days for the activity {elements}: '))
    while quantity<0:
        print("Error: The days cannot be negative.")
        quantity=int(input(f'Report the quantity of days for the activity {elements}: '))
    soma+=quantity
print(f'The total number of days spent on all activities is: {soma}')