balance = 10000
print ("Welcome to ATM")
pin= input("Enter pin:")
if pin == "1234":
    print("\n1.Balance")
    print("2.Deposit")
    print("3.Withdraw")
    choice = int (input("Enter choice:"))
    if  choice==1:
     print ("Balance=",balance)
    elif choice ==2:
        amount = float (input("Deposit amount:"))
        balance+=amount
        print("updated balance=",balance)
    elif choice == 3:
              amount = float (input("Withdraw amount:"))
    if amount<= balance:
                balance -=amount
                print("updated balance=",balance)
    else :
                    print("Insuficient Balance")
else:
        print("Invalid pin")
