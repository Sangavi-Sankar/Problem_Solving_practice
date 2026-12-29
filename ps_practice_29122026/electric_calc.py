def calculate_total_bill(usages):
    total_bill = 0
    for units in usages:
        if units <= 100:
            bill = units * 8
        elif units <= 300:
            bill = (100 * 8) + ((units - 100) * 12)
        else:
            bill = (100 * 8) + (200 * 12) + ((units - 300) * 15)
        total_bill += bill 
    print("Total Final Bill:", total_bill)

usages = [350, 150, 100]
calculate_total_bill(usages)