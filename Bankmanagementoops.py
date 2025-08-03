class CanaraBank():
    minbalance = 5000
    IFSC       = "CNRB00055"

    def __init__(self, name, mobno, adharno, balance, pin):
        self.name    = name
        self.mobnono = mobno
        self.adharno = adharno
        self.balance = balance
        self.pin     = pin

    def details(self):
        print(f"Name: {self.name}")
        print(f"Mobile Number: {self.mobnono}")
        print(f"Adhar Number: {self.adharno}")
        print(f"Balance: {self.balance}")
        print(f"pin : {self.pin}")

    def enter_pin():
        password = int(input("Enter your  4 digit pin: "))
        return password

    def check_balance(self):
        count = 3
        while count > 0:
            print(f"no of chnace available: {count}")
            password = int(input("Enter your  4 digit pin: "))
            if password == self.pin:
                print(f'available balance is {self.balance}')
                break
            else:
                print("your entered pin is incorrect")
                print("try again")
                count -= 1
        else:
            print("no attempt left try again after 40 minute")

    def withdraw(self, amount):
        count = 3
        while count > 0:
            print(f"no of chnace available: {count}")
            pin = int(input("Enter your  4 digit pin: "))
            if pin == self.pin:
                amount = int(input("Enter the amount to withdraw: "))
                if amount > self.balance:
                    print('unsufficient balance')
                elif 100 <= amount <= 5000:
                    if amount % 100 == 0:
                        self.balance = self.balance - amount
                        print("amount debited succesfull...")
                    else:
                        print("eneter valid denominator.....")
                else:
                    print("invalid limit")
                break
            else:
                print("your entered pin is incorrect")
                print("try again")
                count -= 1
        else:
            print("no attempt left try again after 30 minute")

    def deposit(self, amount):
        count=3
        while count>0:
            print(f"no of chnace available: {count}")
            pin = int(input("Enter your  4 digit pin: "))
            if pin == self.pin:
                amount = int(input("Enter the amount to deposite: "))
                
                if 100 <= amount <= 5000:
                    if amount % 100 == 0:
                        self.balance = self.balance + amount
                        print("amount creadited succesfull............")
                    else:
                        print("eneter valid denominantaor.....")
                else:
                    print("invalid limit")
                break
            else:
                print("your entered pin is incorrect")
                print("try again")
                count -= 1
        else:
            print("no attempt left try again after 40 minute")

    def pinchange(self, newpin):
        oldpin = int(input("Enter old pin: "))
        if self.pin == oldpin:
            newpin = int(input("Enter new pin: "))
            self.pin = newpin
            print("pin changed succesfully")
        else:
            print("old pin is not correct")

    def adharchange(self, newadhar):
        oldadhar = int(input("Enter old adhar: "))
        if self.adharno == oldadhar:
            newadhar = int(input("Enter new adhar: "))
            self.adharno = newadhar
            print("Adhar changed succesfully")
        else:
            print("old adhar is not correct")
    @classmethod 
    def modifiedetails(cls):
        cls .mainbalance = 0
    @classmethod
    def modifyname(cls):
        cls .name= 0
        
customer1 = CanaraBank("Mr.Prabhat", 9873271024,736789873452 , 43000 , 1873 )
customer2 = CanaraBank("Mr.Pranay", 8873245681,213498763298 , 138000 , 1818 )
customer3 = CanaraBank("Mr.Modi", 9988443210, 453323889934  , 290000  , 1924 )       
        
        
         
print(customer3.minbalance)
print(customer1.pin)
print(customer2.balance)
print(customer3.name)
print(customer1.withdraw)