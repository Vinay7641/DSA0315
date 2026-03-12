import re

sentence = "The smart student solved the problem"

pattern = r'(The|the)\s+\w+'

matches = re.findall(pattern, sentence)

print("Noun Phrases Found:", matches)