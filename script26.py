english_to_french = {
    "artificial": "artificielle",
    "intelligence": "intelligence",
    "is": "est",
    "the": "la",
    "future": "avenir"
}

text = "Artificial intelligence is the future"

words = text.lower().split()

translation = []

for word in words:
    if word in english_to_french:
        translation.append(english_to_french[word])
    else:
        translation.append(word)

print("French Translation:")
print(" ".join(translation))