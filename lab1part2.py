principle=float(input("enter your principle amount :"))
rate=float(input("emter your annual interest rate :"))
years=int(input("enter the number of years :"))
rate=(principle*rate*years)/100
total_amount=principle+rate
print("interest =",rate,"total amount =",total_amount)