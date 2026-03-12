sentence = "I went to the bank to deposit money"

dictionary = {
    "bank": [
        "financial institution that keeps money",
        "land beside a river"
    ]
}

context = sentence.split()

best_sense = ""
max_overlap = 0

for sense in dictionary["bank"]:
    overlap = len(set(context) & set(sense.split()))

    if overlap > max_overlap:
        max_overlap = overlap
        best_sense = sense

print("Best Sense:", best_sense)