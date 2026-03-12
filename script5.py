import random
import re

words = ["running", "studies", "playing", "easily"]

suffix_rules = [
    (r'ing$', ''),   # remove ing
    (r'ies$', 'i'),  # ies -> i
    (r'ly$', ''),    # remove ly
    (r's$', '')      # remove s
]

def random_stem(word):
    pattern, replacement = random.choice(suffix_rules)

    if re.search(pattern, word):
        return re.sub(pattern, replacement, word)
    else:
        return word


for w in words:
    print(w, "->", random_stem(w))