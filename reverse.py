num=1234
rv=0
while num>0:
    # print("num",num)
    digit=num%10
    rv=rv*10+digit
    num=num//10
    # print("num1",num)
print(rv)    