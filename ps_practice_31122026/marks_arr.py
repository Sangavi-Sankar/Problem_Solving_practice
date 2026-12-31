marks=[25, 65, 80, 35, 90, 40]
mark=40
em_lst=[]
for i in range(len(marks)):
    if marks[i]>=mark:
        em_lst.append(marks[i]) 
print(em_lst)