import re

text = "Vinay lives in India and works at Google"

words = text.split()

for word in words:

    if re.match(r'[A-Z][a-z]+', word):
        if word in ["India", "USA", "China"]:
            print(word, "-> LOCATION")
        elif word in ["Google", "Microsoft", "Apple"]:
            print(word, "-> ORGANIZATION")
        else:
            print(word, "-> PERSON")