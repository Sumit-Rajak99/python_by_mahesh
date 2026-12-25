# num=int(input("enetr nay number: "))
# count=0
# for i in range(1,num+1):
#     print("i",i)
#     if num%i==0:
#         count=count+1
# if count==2:
#     print("prime number")
# else:
#     print("not prime")    

        
num = int(input("Enter number: "))

if num <= 1:
    print("Not Prime")
else:
    for i in range(2, int(num ** 0.5) + 1):
        print("i",i)
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime Number")