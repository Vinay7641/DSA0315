grammar = {
    "S": [["NP", "VP"]],
    "NP": [["Det", "N"]],
    "VP": [["V", "NP"]],
    "Det": [["the"], ["a"]],
    "N": [["dog"], ["cat"]],
    "V": [["chased"], ["saw"]]
}

sentence = "the dog chased a cat".split()

def parse(symbol, words):
    if not words:
        return False

    if symbol not in grammar:
        return words[0] == symbol

    for rule in grammar[symbol]:
        if parse(rule[0], words[:1]):
            return True
    return False

print("Parsing Attempt:", parse("S", sentence))