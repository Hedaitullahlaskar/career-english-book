import json,re,sys
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'book-data.json').read_text(encoding='utf-8'))
lessons=[x for l in data for m in l['modules'] for x in m['lessons']]
ids=[x['lesson_id'] for x in lessons]
errors=[]
if len(data)!=5: errors.append('Expected five levels')
if sum(len(l['modules']) for l in data)!=40: errors.append('Expected 40 modules')
if len(ids)!=186 or len(set(ids))!=186: errors.append('Lesson count or uniqueness regression')
for l in data:
    for key in ('assessment','capstone'):
        if not l.get(key): errors.append(f"Level {l['level_number']}: missing {key}")
for x in lessons:
    for key in ('title','objectives_html','body_html','practice_html'):
        if not x.get(key): errors.append(f"{x['lesson_id']}: missing {key}")
    if 'answer-key-block' not in x.get('practice_html',''): errors.append(f"{x['lesson_id']}: missing answer key marker")
report={'lessons':len(ids),'unique_ids':len(set(ids)),'status':dict(Counter(x.get('content_track_status') for x in lessons)),'bengali_presence':sum(bool(re.search(r'[\\u0980-\\u09ff]',json.dumps(x,ensure_ascii=False))) for x in lessons),'errors':errors}
print(json.dumps(report,ensure_ascii=False,indent=2))
sys.exit(bool(errors))
