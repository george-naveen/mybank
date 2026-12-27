class Accounts:
    def __init__(self , id  , name , balance):
        self.id = id
        self.name = name
        self.balance =  balance

    def cash_in(self , amount):
        self.balance += amount 
        return self.balance 
    
    def cash_out(self , amount):
        self.balance -= amount
        return self.balance 

    def tranfer_out(self , amount , destination):
        self.balance -= amount
        destination.balance += amount
        return self.balance 
    


