#Name:Rajeshwari S N, Date 17th April 2026 and Module 2
#Task 1
x = 256
y = 256

a = 257
b = 257
is_same_identity = a is b
is_same_value = a == b
status = None 
print(f"memory address of x: {id(x)} \n y:{id(y)} \n a:{id(a)} \n b:{id(b)} \n is_same_identity: {is_same_identity} \n is_same_value: {is_same_value} \n boolean value is {status}")

print("\n")

#Task 2:
hourly_rate = float(input("Hourly Rate:"))
hourly_worked = float(input("Hours Worked:"))
tax_bracket = float(input("Tax Bracket:"))
gross_pay = hourly_rate * hourly_worked
net_pay = gross_pay - (gross_pay* tax_bracket)
print(f"hourly_rate: {type(hourly_rate)} \n hourly_worked: {type(hourly_worked)} \n tax_bracket: {type(tax_bracket)} \n gross_pay: {type(gross_pay)} \n net_pay: {type(net_pay)}")

print("\n")

#Task 3:
title = "OFFICIAL PAYSLIP"
print(f"{title:=^80}")
print(f"{"Hourly Rate:":<25} ${hourly_rate:>5.3f}")
print(f"{"Hours Worked:":<25} ${hourly_worked:>5.3f}")
print(f"{"Tax Bracket:":<25} ${tax_bracket:>5.3f}")
print(f"{'Gross Pay:':<25} ${gross_pay:>5.3f}")
print(f"{'Net Pay:':<25} ${net_pay:>5.3f}")
print(f"{"*":=^60}")
     
      
print("\n")


#Task 4:
a=10; b=5; c=2; d=3; e=2; f=8; g=3
result = (((a+b*c)/(d^e))-f) or g
print(f"result: {result}")
is_valid = result > 0 and result!= None
print(f"Is the result valid? {is_valid}")

print("\n")

#Task 5:
GUEST = 1
USER =2
ADMIN = 4
SUPERUSER = 8
Current_access = GUEST | USER
NEW_SECURE_LEVEL = ADMIN << 1
has_user = (Current_access & USER)
Current_access ^= GUEST
print(f"Current Access: {Current_access} {bin(Current_access)} \n Has User Access: {has_user} {bin(has_user)} \n New Secure Level: {NEW_SECURE_LEVEL}) {bin(NEW_SECURE_LEVEL)}")
