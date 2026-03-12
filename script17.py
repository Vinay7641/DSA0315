wordnet = {
    "car": ["automobile", "vehicle", "motorcar"],
    "happy": ["joyful", "cheerful", "glad"],
    "fast": ["quick", "rapid", "speedy"]
}

word = "car"

if word in wordnet:
    print("Synonyms:", wordnet[word])
else:
    print("Word not found")