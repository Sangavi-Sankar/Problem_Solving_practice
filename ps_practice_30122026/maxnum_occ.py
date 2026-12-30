def count_max_occurrences(arr):
    if not arr:
        return 0

    max_val = arr[0]
    count = 0

    for num in arr:
        if num > max_val:
            max_val = num
            count = 1  
        elif num == max_val:
            count += 1  

    return count


nums = [3, 1, 5, 5, 7, 5]
print(count_max_occurrences(nums))