import json
from dotenv import load_dotenv
import anthropic
from pypdf import PdfReader

load_dotenv ()
client = anthropic.Anthropic ()


reader = PdfReader('week3/sample.pdf')
text = ''
for i in range(5) :
    text = text + reader.pages[i].extract_text ()

prompt = """From the tender text below, return ONLY valid JSON, no other text, with these keys:
tender_number, buyer, subject, quantity, submission_deadline, bid_security.
Use null if a value is not in the text.

TEXT:
""" + text


message = client.messages.create (
    model="claude-haiku-5-5",
    max_tokens=1500,
    messages=[{"role": "user", "content": prompt}],
)


answer = ''
for block in message.content:
    if block.type == 'text':
        answer = answer + block.text
print(answer)

print('Stop reason:', message.stop_reason)
print('Answer:', repr(answer))

start = answer.find('{')
end = answer.rfind('}')
if start == -1:
    print('No JSON in the answer, stopping.')
    quit()
answer = answer[start:end + 1]


data = json.loads (answer)
print(data['tender_number'])

with open('week3/tender_summary.json', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws.append(['Field', 'Value'])
for key in data:
    ws.append([key, data[key]])
wb.save('week3/tender_summary.xlsx')
print('Saved JSON and Excel')