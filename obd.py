import math 
# acept number from user 
num = int(input("enter the number:"))

# a) square root
sqrt_num = math.sqrt(num)
print("square root:",sqrt_num)

# b) square
square = num**2
print("square:",square)

#c)cube
cube = num**3
print("cube",cube)

#d)check for prime
is_prime = True
if num<=1:
    is_prime = false
    
else:
    for i in range(2,num):
        if num % 1 ==0:
            is_prime==False
            break
        
if is_prime:
    print(num,"it is a prime number")
else:
    print("is not a prime number")
    
#e) factorial
fact = 1
for i in range(1,num + 1):
    fact*=1
print("factorial:",fact)

#f)prime factors
print("prime factors:")
temp = num
for i in range(2,num + 1):
    while temp % i == 0:
        print(i,end="")
        temp //= i
