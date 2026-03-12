import re

words = ["running", "better", "cars", "wolves"]

def morphological_analysis(word):

    # plural nouns
    if re.search(r'ies$', word):
        return re.sub(r'ies$', 'y', word)

    elif re.search(r'ves$', word):
        return re.sub(r'ves$', 'f', word)

    elif re.search(r's$', word) and not re.search(r'ss$', word):
        return re.sub(r's$', '', word)

    # verbs ending with ing
    elif re.search(r'ing$', word):
        return re.sub(r'ing$', '', word)

    # comparative adjectives
    elif word == "better":
        return "good"

    else:
        return word


for word in words:
    lemma = morphological_analysis(word)
    print(word, "->", lemma)