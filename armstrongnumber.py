# Find length of number 3   
#    separate each number 1,5,3   
#    1 power length of number    
#    sum    
#    check condition 

n = int(input("Enter a number: "))
temp = n
length = len(str(n))
s = 0

while temp > 0:
    digit = temp % 10
    s = s + digit ** length
    temp = temp // 10

if s == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
