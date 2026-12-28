a=int(input())
b=int(input())
c=int(input())
gcd=1
if a<b and a<c:
    gcd=a
elif b<c:
    gcd=b
elif c<a and a<b:
    gcd=c
for i in range(1,gcd):
    if a%2==0 and b%2==0 and c%2==0:
        gcd=i
print(gcd)
