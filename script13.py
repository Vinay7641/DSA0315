tree = {
    "S": ["NP", "VP"],
    "NP": ["Det", "N"],
    "VP": ["V", "NP"],
    "Det": "the",
    "N": "dog",
    "V": "chased"
}

print("Parse Tree")

print("S")
print("├── NP")
print("│   ├── Det -> the")
print("│   └── N -> dog")
print("└── VP")
print("    ├── V -> chased")
print("    └── NP")
print("        ├── Det -> the")
print("        └── N -> cat")