n = 153

temp = n
power = len(str(n))
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp = temp // 10

if total == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")