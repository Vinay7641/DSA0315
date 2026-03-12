text = "Vinay has a laptop. He uses it daily."

sentences = text.split(".")

name = "Vinay"

for sentence in sentences:
    if "He" in sentence:
        sentence = sentence.replace("He", name)
    print(sentence)
