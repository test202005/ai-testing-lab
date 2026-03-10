
import json
from collections import Counter
with open('fragments.jsonl', 'r', encoding='utf-8') as f:
    items = [json.loads(line) for line in f]
    # 按 author + content 统计
    keys = [(i.get('author'), i.get('content')) for i in items]
    dup = [k for k, v in Counter(keys).items() if v > 1]
    if dup:
        print('发现重复记录:', dup)
    else:
        print('无重复记录')
