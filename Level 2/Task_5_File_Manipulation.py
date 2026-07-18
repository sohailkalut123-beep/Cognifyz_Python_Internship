file = open("sample.txt", "r")

words = file.read().lower().split()
file.close()

count = {}

for word in words:
    count[word] = count.get(word, 0) + 1

for word in sorted(count):
    print(word, ":", count[word])