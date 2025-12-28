def isPrime(n):
    cnt=0
    for i in range(1,n+1):
        if n%i==0:
            cnt+=1
    if cnt==2:            
            return Ture
    else:
        return False
n=int(input("Enter a number:"))
print(isPrime(n))