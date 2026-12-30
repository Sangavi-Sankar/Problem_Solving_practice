num = int(input())
sum = 0

if num > 1:
    for i in range(1, (num// 2) + 1):
        if num % i == 0:
            sum = sum + 1

    if sum == 1:
        print("prime")
    else:
        print("not prime")
else:
    print("not prime")