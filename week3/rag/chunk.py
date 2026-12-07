import json
from pypdf import PdfReader


reader = PdfReader('week3/sample.pdf')
chunks = []


for i in range(len(reader.pages)):
    text = reader.pages[i].extract_text()
    if len(text.split()) < 20:
        continue
    chunks.append({'page' : i+1, 'text' : text})


print('Pages:', len(reader.pages))
print('Chunks:', len(chunks))
print(chunks[10] ['page'])
print(chunks[10] ['text'] [:300])


with open('rag/chunks.json', 'w') as f:
    json.dump(chunks, f, indent=2, ensure_ascii=False)
print('Saved rag/chunks.json')
