"""Historical educational OOP script (preserved for learning traceability).

NOTE: This early exercise stores a password parameter in memory for demonstration only.
For the improved PBKDF2-HMAC-SHA256 implementation, see projects/01-oop-banking-system/.
"""

class Bank:
    def __init__(self,name,password,balance):
        self.name=name
        self.password=password
        self.__balance=balance
        self.is_logged_in= False


    def logout(self):
        self.is_logged_in = False

    def login(self,name,password):
        if name==self.name and password==self.password:
            self.is_logged_in= True
            print("Loggin Successful")
            print("You will be allowed to perform every task only 1 time")
        else:
            self.is_logged_in = False
            print("Invalid Credentials")

    
    def withdraw(self, amount):
        if not self.is_logged_in:
             print("Please loggin first")
             return
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful")
            print("Total Amount:",self.__balance)
        else:
            print("Insufficient balance")
        self.is_logged_in= False

    def deposit(self, amount):
        if not self.is_logged_in:
             print("Please loggin first")
             return

        self.__balance += amount
        print("Deposit successful")
        print("Total Amount:",self.__balance)
        self.is_logged_in = False

    def check_balance(self):
        if not self.is_logged_in:
            print("Please login first")
            return
        self.is_logged_in = False
        print("Balance:",self.__balance)
        self.logout()
        