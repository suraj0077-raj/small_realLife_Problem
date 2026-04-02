print("-----Simple Interst Calculator-----")
def calculate_interest(p,t):
    if p < 50000:
        return p*5*t/100
    else:
        return p*7*t/100
c_name = input("Enter customer name:")
c_number = int(input("Enter account number:"))
principal =float(input("Enter the principal value:"))
time = int(input("Enter the years:"))

s_i =calculate_interest(principal,time)
total_amount = principal + s_i

print("Customer Name:", c_name)
print("Account Number:",c_number)
print("Simple Interest:",s_i)
print("Total amount:",total_amount)