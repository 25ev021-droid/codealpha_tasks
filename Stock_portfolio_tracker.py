stocks = {"BAT": 300, "BALL": 150 , "GLOVES": 250, "LEG PAD": 500}
amount = 0
x = []
for i in stocks.keys():
    x.append(i)
print(x)
while True:
    print("1.Add stock")
    print("2.Exit")
    ch =int(input("Enter the choice: "))
    if(ch == 1):
        y = input("Enter stock name: ")
        z = int(input("Enter quantity: "))
        found = False
        for g,h in stocks.items():
            if(g == y.upper()):
                amount= amount + (h*z)
                found = True
        if not found:
            print("Stock not found!")
        print("Total amount: ", amount)
    elif(ch == 2):
        print("Final amount: ",amount)
        break
    else:
        print("Enter correct choice!")
    
        
                
    
