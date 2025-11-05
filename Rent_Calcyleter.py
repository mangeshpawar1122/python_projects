# # inputs we need from the user
# rent amount
# total food ordered for  snacking
# electricity bill
# charge per unit
# person living in flat/room


# # output
# total amount you've to pay is



rent=int(input("Enter the rent amount: "))
food=int(input("Enter the total food ordered for snacking: "))
electricity=int(input("Enter the electricity bill: "))
charge_per_unit=int(input("Enter the charge per unit: "))
persons=int(input("Enter the number of persons living in the flat/room: "))



total_electricity_bill=electricity*charge_per_unit

total_amount=rent+food+total_electricity_bill

amount_per_person=total_amount/persons

print("Total amount you've to pay is:",amount_per_person)