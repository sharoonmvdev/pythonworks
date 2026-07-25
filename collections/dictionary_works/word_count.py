
words = ["hello","hai","hai","hai","hello"]

# word_count = "hello":2  "hai":3

word_count = {}

for w in words:

    if w in word_count:

        word_count[w] += 1

    else:

        word_count[w] = 1

print(word_count)