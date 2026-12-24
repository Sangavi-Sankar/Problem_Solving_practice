words = ["zebra","apple","ant","banana"]

smallest = words[0]

for word in words:
    i = 0
    while i < len(word) or i < len(smallest):
        if i == len(word):
            smallest = word
            break
        if i == len(smallest):
            break
        if word[i] < smallest[i]:
            smallest = word
            break
        if word[i] > smallest[i]:
            break
        i = i + 1

print(smallest)
