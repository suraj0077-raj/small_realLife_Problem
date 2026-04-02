print("-----Electricity Bill Calculator-----")
def calculate_bill(units):
    if units <= 100:
        bill = units*5
    elif units <= 200:
        bill = 100*5 + (units-100)*7
    elif units >= 200:
        bill = 100*5 + 100*7 + (units-200)*10
    if bill >= 5000:
        bill = bill+bill*0.05
    return bill
c_name = input("Enter customer name: ")
c_number = int(input("Enter consumer number:"))
units = float(input("Enter consumed units:"))
bill = calculate_bill(units)
print("Customer Name:", c_name)
print("Consumer Number:", c_number)
print("Total Bill:",bill)
print(f"Total bill of {c_name} having consumer id {c_number} is {bill}")