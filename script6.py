import random
from collections import defaultdict

text = "data science is fun and science is powerful"

words = text.split()

bigrams = defaultdict(list)

for i in range(len(words) - 1):
    bigrams[words[i]].append(words[i+1])

# start with a word that has a next word
word = random.choice(list(bigrams.keys()))

result = [word]

for i in range(10):

    if word not in bigrams or len(bigrams[word]) == 0:
        break

    next_word = random.choice(bigrams[word])
    result.append(next_word)
    word = next_word

print("Generated Text:")
print(" ".join(result))