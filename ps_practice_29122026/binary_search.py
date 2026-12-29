def binary_search(arr,target):
    low=0
    high=len(arr)-1
    count=0
    while high>=low:
        mid=(high+low)//2
        if arr[mid]==target: 
            count+=1
            break
        elif arr[mid]<target:
            high=mid-1
            count+=1
        elif arr[mid]>target:
            low=mid+1
            count+=1
    print("Camparisions:",count)
binary_search([34,23,12,11,4],11)