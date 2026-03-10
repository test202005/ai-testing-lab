# 在 backend 目录执行
import json
with open('fragments.jsonl', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    print(f'总记录数: {len(lines)}')
    # 验证每行都是合法 JSON
    for i, line in enumerate(lines):
        try:
            json.loads(line)
        except:
            print(f'第 {i+1} 行 JSON 解析失败')
            break
    else:
        print('所有记录 JSON 格式正确')
