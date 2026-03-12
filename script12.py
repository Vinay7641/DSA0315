grammar = {
    "S": [["NP","VP"]],
    "NP": [["Det","N"]],
    "VP": [["V","NP"]],
    "Det": ["the","a"],
    "N": ["dog","cat"],
    "V": ["sees","likes"]
}

sentence = "the dog sees a cat".split()

for word in sentence:
    found = False
    for key in grammar:
        if word in grammar[key]:
            print(word, "->", key)
            found = True
    if not found:
        print(word, "-> Unknown")