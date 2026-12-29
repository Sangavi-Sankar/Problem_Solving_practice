def bet_num(arr,a,b):
    sum=0
    for i in range(len(arr)):
        if arr[i]>a and arr[i]<b:
            sum=sum+arr[i]
    print(sum)
bet_num([12,34,56,23,45],23,60)