#ATM withdrawal system
#predefined correct pin
correct_pin="1234"
#user inputs required
name=input("Enter account holder name: ")
balance=float(input("Enter account balance: "))
daily_limit=float(input("Enter daily withdraw limit:"))
withdrawn_today=float(input("Amount withdrawn today:"))
entered_pin=input("Enter ATM PIN:")
withdraw_amount=float(input("Enter withdrawal amount:"))
print("\n--- Transaction status---")
#validation using nested conditions
if entered_pin != correct_pin:
    print("Transaction failed:Invalid pin")
elif withdraw_amount<=0:
    print("Transaction failed:Invalid withdrawal amount")
elif withdraw_amount>balance:
    print("transaction failed:insufficient balance")
elif (withdrawn_today+withdraw_amount)>daily_limit:
    print("transaction failed:daily limit exceeded")
elif (balance-withdraw_amount)<1000:
    print("transaction failed:minimum balance rule violated")
else:
    balance -= withdraw_amount
    print("transaction successful")
    print("remaining balance:",balance)