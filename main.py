amount=int(input("Enter the amount"))
note100=amount//100
note50=(amount%100)//50
note20=((amount%100)%50)//20
note10=(((amount%100)%50)%20)//10
print("The number of 100 Hong Kong dollars are:", note100)
print("The number of 50 Hong Kong dollars are:", note50)
print("The number of 20 Hong Kong dollars are:", note20)
print("The number of 10 Hong Kong dollars are:", note10)