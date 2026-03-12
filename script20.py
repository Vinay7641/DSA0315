import math

documents = [
"data science is fun",
"machine learning is powerful",
"data analysis and science"
]

query = "data science"

words = query.split()

scores = []

for doc in documents:
    score = 0
    for word in words:
        tf = doc.split().count(word)
        df = sum(1 for d in documents if word in d)
        idf = math.log(len(documents)/df)
        score += tf * idf
    scores.append(score)

print("Document Scores:", scores)