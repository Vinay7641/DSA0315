import random
from collections import defaultdict

text = "artificial intelligence is transforming the world artificial intelligence is powerful"

words = text.split()

markov_chain = defaultdict(list)

for i in range(len(words)-1):
    markov_chain[words[i]].append(words[i+1])

# choose start word that has next words
word = random.choice(list(markov_chain.keys()))

generated = [word]

for i in range(10):

    if word not in markov_chain or len(markov_chain[word]) == 0:
        break

    next_word = random.choice(markov_chain[word])
    generated.append(next_word)
    word = next_word

print("Generated Text:")
print(" ".join(generated))