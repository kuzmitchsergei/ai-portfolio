import json
from dotenv import load_dotenv
import anthropic


load_dotenv ()
client = anthropic.Anthropic ()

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


context = ''
for score, page in results[:3]:
    for chunk in chunks:
        if chunk['page'] == page:
            context = context + '\n\n--- Page ' + str(page) + ' ---\n' + chunk['text']


prompt = '''Answer the question using ONLY the tender pages below.
Cite the page number for every fact, like this: (page 59).
If the answer is not in these pages, reply exactly: Not found in the retrieved pages.

QUESTION: ''' + question + '''

PAGES:''' + context

message = client.messages.create(
    model='claude-haiku-5-5',
    max_tokens=2000,
    messages=[{'role': 'user', 'content': prompt}],
)

answer = ''
for block in message.content:
    if block.type == 'text':
        answer = answer + block.text
print()
print('ANSWER:', answer)