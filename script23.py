text = "Data science is interesting. It helps analyze data. It is useful."

sentences = text.split(".")

coherence = 0

for i in range(len(sentences) - 1):
    words1 = set(sentences[i].split())
    words2 = set(sentences[i + 1].split())

    coherence += len(words1 & words2)

print("Coherence Score:", coherence)