import random

tag_prob = {
    "dog": ["NN"],
    "runs": ["VB"],
    "fast": ["RB"],
    "cat": ["NN"],
    "eats": ["VB"]
}

sentence = ["dog", "runs", "fast"]

for word in sentence:
    tag = random.choice(tag_prob.get(word, ["NN"]))
    print(word, "->", tag)