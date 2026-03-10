import json
from itertools import islice

FILE = "fragments.jsonl"
CONTEXT = 2  # 打印坏行前后各2行

def safe_repr(s: str, limit: int = 300) -> str:
    r = repr(s)
    return r if len(r) <= limit else r[:limit] + "...(truncated)"

with open(FILE, "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"总行数: {len(lines)}")

bad_idx = None
bad_exc = None

for i, line in enumerate(lines, 1):
    try:
        json.loads(line)
    except Exception as e:
        bad_idx = i
        bad_exc = e
        break

if bad_idx is None:
    print("✅ 所有记录 JSON 格式正确")
    raise SystemExit(0)

print("=" * 70)
print(f"❌ 第 {bad_idx} 行 JSON 解析失败")
print("- 错误类型:", type(bad_exc).__name__)
print("- 错误信息:", str(bad_exc))
print("- 原始行 repr:", safe_repr(lines[bad_idx - 1]))
print("- 原始行 strip 后 repr:", safe_repr(lines[bad_idx - 1].strip()))
print("=" * 70)

start = max(1, bad_idx - CONTEXT)
end = min(len(lines), bad_idx + CONTEXT)

print(f"上下文（第 {start}~{end} 行）：")
for j in range(start, end + 1):
    prefix = ">>" if j == bad_idx else "  "
    print(f"{prefix} {j:04d}: {safe_repr(lines[j - 1])}")