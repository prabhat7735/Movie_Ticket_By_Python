def SingleTon(arg):
    L=[]
    def inner():
       if len(L)==0:
           obj=arg()
           L.append(obj)
       return L[0]
    return inner

@SingleTon
class BBB():
    def __init__(self):
        self.seats=200
    def Booking(self):
        print(f'Available Seats={self.seats}')
        tickets=int(input('Enter the number of tickets: '))
        if 0 < tickets <= self.seats:
            self.process_payment(tickets)
        else:
            print('Invalid Seats')
    
    def process_payment(self, tickets):
        total_amount = tickets * 150  # Assuming 150 per ticket
        print(f'Total amount to pay: ₹{total_amount}')
        print('Payment Options:')
        print('1) Credit/Debit Card')
        print('2) Net Banking')
        print('3) UPI')
        print('4) Cash')
        
        payment_option = int(input('Select payment method (1-4): '))
        
        if payment_option in [1, 2, 3, 4]:
            # In a real system, you would process payment here
            print(f'Payment of ₹{total_amount} successful!')
            self.seats -= tickets
            print('Tickets Booked Successfully')
        else:
            print('Invalid payment option')

@SingleTon
class Ananta():
    def __init__(self):
        self.seats=250
    def Booking(self):
        print(f'Available Seats={self.seats}')
        tickets=int(input('Enter the number of tickets: '))
        if 0 < tickets <= self.seats:
            self.process_payment(tickets)
        else:
            print('Invalid Seats')
    
    def process_payment(self, tickets):
        total_amount = tickets * 180  # Different price for this theater
        print(f'Total amount to pay: ₹{total_amount}')
        print('' \
        'Payment Options:')
        print('1) Credit/Debit Card')
        print('2) Net Banking')
        print('3) UPI')
        print('4) Cash')
        
        payment_option = int(input('Select payment method (1-4): '))
        
        if payment_option in [1, 2, 3, 4]:
            print(f'Payment of ₹{total_amount} successful!')
            self.seats -= tickets
            print('Tickets Booked Successfully')
        else:
            print('Invalid payment option')

@SingleTon
class Kubera():
    def __init__(self):
        self.seats=300
    def Booking(self):
        print(f'Available Seats={self.seats}')
        tickets=int(input('Enter the number of tickets: '))
        if 0 < tickets <= self.seats:
            self.process_payment(tickets)
        else:
            print('Invalid Seats')
    
    def process_payment(self, tickets):
        total_amount = tickets * 120  # Different price for this theater
        print(f'Total amount to pay: ₹{total_amount}')
        print('Payment Options:')
        print('1) Credit/Debit Card')
        print('2) Net Banking')
        print('3) UPI')
        print('4) Cash')
        
        payment_option = int(input('Select payment method (1-4): '))
        
        if payment_option in [1, 2, 3, 4]:
            print(f'Payment of ₹{total_amount} successful!')
            self.seats -= tickets
            print('Tickets Booked Successfully')
        else:
            print('Invalid payment option')

def BMyS():
    print('  1) BBB1 \n 2) Ananta \n 3) Kubera')
    selection = int(input('Select the movie to watch: '))
    if selection==1:
        user=BBB()
        user.Booking()
    elif selection==2:
        user=Ananta()
        user.Booking()
    elif selection==3:
        user=Kubera()
        user.Booking()
    else:
        print("Invalid Option")

def District():
    print('1) BBB1 \n 2) Ananta \n 3) Kubera')
    selection = int(input('Select the movie to watch: '))
    if selection==1:
        user=BBB()
        user.Booking()
    elif selection==2:
        user=Ananta()
        user.Booking()
    elif selection==3:
        user=Kubera()
        user.Booking()
    else:
        print("Invalid Option")

# Example usage
print("Welcome to Movie Ticket Booking System")
print("1) BMyS Theater\n2) District Theater")
theater_choice = int(input("Select theater (1-2): "))

if theater_choice == 1:
    cust1 = BMyS()
    print('--------------')
    cust2 = BMyS()
    print('---------------')
    cust3 = BMyS()
elif theater_choice == 2:
    cust1 = District()
    print('----------')
    cust2 = District()
    print('-----------')
    cust3 = District()
else:
    print("Invalid theater choice")