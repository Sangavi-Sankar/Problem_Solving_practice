arr=["", "m 7"]
sum=0
x=0
res=0
for i in range(0,len(arr)):
  x=arr[i].split()
  if len(x)==0:
    continue
  elif x[0]=="m":
    res=500*int(x[1])
  elif x[0]=="j":
    res=3000*int(x[1])
  elif x[0]=="t":
    res=1500*int(x[1])
  elif x[0]=="p":
    res=10*int(x[1])
  sum=sum+res
print(sum)