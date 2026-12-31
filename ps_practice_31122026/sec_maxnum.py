nums=[3,1,4,4,5,2,5,7,7]
first=nums[0]
import math
second=-math.inf
for i in range(1,len(nums)):
  if nums[i]>first:
    second=first
    first=nums[i]
  elif nums[i]>second and nums[i]!=first:
    second=nums[i]
print(second)
