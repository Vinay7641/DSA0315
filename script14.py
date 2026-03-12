subjects = {"he":"singular", "she":"singular", "they":"plural"}
verbs = {"runs":"singular", "run":"plural"}

sentence = "he runs".split()

subject = sentence[0]
verb = sentence[1]

if subjects.get(subject) == verbs.get(verb):
    print("Sentence Agreement Correct")
else:
    print("Agreement Error")