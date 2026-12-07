import json


with open('rag/chunks.json') as f:
    chunks = json.load(f)


question = input('Question: ')
words = []
for w in question.lower().split():
    w = w.strip('?.,')
    stop = ['what', 'which', 'when', 'where', 'does', 'there', 'this', 'that', 'with', 'from']
    if len(w) > 3 and w not in stop:
        words.append(w)
print('Search words:', words)


results = []
for chunk in chunks:
    text = chunk['text'].lower()
    score = 0
    for w in words:
        score = score + text.count(w)
    results.append((score, chunk['page']))


results.sort(reverse=True)
for score, page in results[:3]:
    print('Page', page, 'score', score)
    