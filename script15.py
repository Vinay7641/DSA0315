import random

grammar = {
"S":[("NP VP",1.0)],
"NP":[("Det N",0.6),("Name",0.4)],
"VP":[("V NP",1.0)]
}

def choose(rule):
    return random.choice(grammar[rule])[0]

print("Random rule for NP:", choose("NP"))