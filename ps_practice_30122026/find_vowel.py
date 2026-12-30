word=input()
count=0
for i in range(len(word)):
    if word[i] in "AEIOUaeiou":
        count+=1
print(count)