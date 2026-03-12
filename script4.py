import re

def pluralize(noun):
    if re.search('[sxz]$', noun) or re.search('(sh|ch)$', noun):
        return noun + "es"
    elif re.search('[^aeiou]y$', noun):
        return noun[:-1] + "ies"
    else:
        return noun + "s"


words = ["cat", "bus", "box", "baby"]

for w in words:
    print(w, "->", pluralize(w))