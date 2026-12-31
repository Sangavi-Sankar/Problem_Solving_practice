names=["arun","kavitha","savitha","pavi"]
salary=[10000,34500,45000,67800]
max_salary=salary[0]
max_index=0
for i in range(1,len(salary)):
    if salary[i]>max_salary:
        max_salary=salary[i]
        max_index=i
print(names[max_index])