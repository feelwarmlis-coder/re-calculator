first_rate=float(input("처음 등락률 : "))
first_price=float(input("처음 등락금액 : "))


expected_rate=float(input("기대 등락률 : "))

expected_price=(first_price*expected_rate)/first_rate

current_price=float(input("현재 주가: " ))

up_price=current_price+(expected_price-first_price)
down_price=current_price-(expected_price-first_price)

if(expected_rate>=0):
    print(expected_rate,"%에 따른 주가", up_price)
else:
    print(expected_rate,"%에 따른 주가", down_price)


