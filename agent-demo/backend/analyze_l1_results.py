#!/usr/bin/env python3
"""
L1 决策层压测结果分析脚本

使用方法：
1. 在 JMeter 中添加 "保存响应到文件" 监听器，保存为 l1_responses.jsonl
2. 每行一个 JSON 响应
3. 运行此脚本：python analyze_l1_results.py
"""

import json
import csv
from collections import defaultdict

def load_expected(csv_path='l1_test_data.csv'):
    """加载预期结果"""
    expected = {}
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            expected[row['text']] = {
                'action': row['expected_action'],
                'no_tool': row['expect_no_tool'] == '1'
            }
    return expected

def load_responses(jsonl_path='l1_responses.jsonl'):
    """加载实际响应"""
    responses = []
    with open(jsonl_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                resp = json.loads(line)
                responses.append(resp)
            except json.JSONDecodeError:
                continue
    return responses

def analyze(responses, expected):
    """分析结果"""
    total = len(responses)
    action_correct = 0
    tool_correct = 0
    errors = []

    # 按输入文本分组
    by_text = defaultdict(list)
    for resp in responses:
        input_text = resp.get('input_text', '')
        by_text[input_text].append(resp)

    # 统计���个输入的结果
    for text, resp_list in by_text.items():
        if text not in expected:
            print(f"⚠️  未知输入: {text}")
            continue

        exp = expected[text]

        # 统计该输入的 action 分布
        action_dist = defaultdict(int)
        tool_dist = defaultdict(int)

        for resp in resp_list:
            action = resp.get('action', 'unknown')
            tool_called = resp.get('tool_called')

            action_dist[action] += 1
            if tool_called:
                tool_dist[tool_called] += 1
            else:
                tool_dist['none'] += 1

        # 检查 action 是否一致
        if len(action_dist) == 1 and list(action_dist.keys())[0] == exp['action']:
            action_correct += 1
        else:
            errors.append({
                'text': text,
                'type': 'action_mismatch',
                'expected': exp['action'],
                'actual': dict(action_dist)
            })

        # 检查 tool 调用是否符合预期
        expected_no_tool = exp['no_tool']
        actual_no_tool = tool_dist.get('none', 0) == len(resp_list)

        if expected_no_tool == actual_no_tool:
            tool_correct += 1
        else:
            errors.append({
                'text': text,
                'type': 'tool_mismatch',
                'expected_no_tool': expected_no_tool,
                'actual_tool_dist': dict(tool_dist)
            })

    total_inputs = len(by_text)

    return {
        'total_requests': total,
        'total_inputs': total_inputs,
        'action_accuracy': action_correct / total_inputs if total_inputs > 0 else 0,
        'tool_accuracy': tool_correct / total_inputs if total_inputs > 0 else 0,
        'errors': errors
    }

def print_report(result):
    """打印分析报告"""
    print("=" * 60)
    print("L1 决策层压测结果分析")
    print("=" * 60)
    print(f"总请求数: {result['total_requests']}")
    print(f"不同输入数: {result['total_inputs']}")
    print()
    print(f"路由准确率: {result['action_accuracy']*100:.1f}%")
    print(f"工具调用准确率: {result['tool_accuracy']*100:.1f}%")
    print()

    if result['errors']:
        print("❌ 发现问题:")
        print("-" * 60)
        for err in result['errors']:
            print(f"\n输入: {err['text']}")
            if err['type'] == 'action_mismatch':
                print(f"  预期 action: {err['expected']}")
                print(f"  实际分布: {err['actual']}")
            elif err['type'] == 'tool_mismatch':
                print(f"  预期不调用工具: {err['expected_no_tool']}")
                print(f"  实际工具分布: {err['actual_tool_dist']}")
    else:
        print("✅ 所有测试通过！")

    print("=" * 60)

def main():
    # 加载预期结果
    expected = load_expected()
    print(f"✅ 加载预期结果: {len(expected)} 条")

    # 加载实际响应（这里需要你从 JMeter 导出）
    # 暂时生成示例数据
    print("\n⚠️  请先从 JMeter 导出响应数据：")
    print("   1. 添加 '保存响应到文件' 监听器")
    print("   2. 文件名: l1_responses.jsonl")
    print("   3. 重新运行压测")
    print("\n或者使用下面的 JMeter 配置自动保存...")

    # JMeter 配置说明
    print("\n" + "=" * 60)
    print("JMeter 配置指南")
    print("=" * 60)
    print("""
1. 添加 CSV Data Set Config:
   - 文件名: l1_test_data.csv
   - 变量名: text,expected_action,expect_no_tool
   - 分隔符: ,
   - 循环: False

2. HTTP 请求:
   - 路径: /api/input?debug=true
   - Body: {"text": "${text}", "author": "user_l1_test"}

3. 添加 JSR223 Listener (保存响应):
   - 语言: groovy
   - 脚本:
     import groovy.json.*
     def response = prev.getResponseDataAsString()
     def file = new File("l1_responses.jsonl")
     file.append(response + "\\n", "UTF-8")

4. 运行压测后，再执行: python analyze_l1_results.py
    """)

if __name__ == "__main__":
    main()
