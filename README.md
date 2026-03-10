# AI Testing Lab

一个用于探索 **AI辅助软件测试 / Agent自动化测试 / 自愈测试(Self-healing Test)** 的实验仓库。

本仓库主要记录在实践 AI + 自动化测试过程中，一些真实的实验与工程探索。

---

# 项目背景

在传统自动化测试中，测试脚本经常因为以下原因失败：

- UI元素定位变化
- 文案微调
- 断言不稳定
- 页面结构变化

这些问题会导致 **自动化测试维护成本非常高**。

随着大模型的发展，可以探索一种新的测试模式：

**AI辅助自动化测试（AI-assisted Testing）**

目标包括：

- AI生成测试脚本
- AI分析测试失败原因
- AI自动修复测试脚本
- AI辅助维护自动化测试

---

# 实验内容

目前包含一个基础实验：

## Codex + Playwright 自动化测试脚本自修复实验

实验流程：


测试脚本执行
↓
脚本失败
↓
AI分析失败原因
↓
AI生成最小修改方案
↓
自动修复测试脚本
↓
重新执行验证


示例场景：

1. 按钮文本变化导致定位失败
2. placeholder变化导致输入框定位失败
3. 断言文本错误导致测试失败

AI会：

- 分析报错日志
- 定位问题代码
- 给出最小修复方案
- 自动修改代码
- 重新运行测试

---

# 技术栈

- Playwright
- Node.js
- AI Coding Agent (Codex / Cursor / Claude Code)

---

# 目录结构


ai-testing-lab
│
├─ tests
│ └─ playwright
│ ├─ tests
│ │ ├─ baidu.spec.js
│ │ └─ punch-agent.spec.js
│ │
│ ├─ package.json
│ └─ playwright.config.js


---

# 如何运行

进入 Playwright 测试目录：


cd tests/playwright


运行测试：


npx playwright test


可视化执行：


npx playwright test --headed


---

# 示例测试

## 百度搜索测试


baidu.spec.js


自动执行：

- 打开百度
- 输入关键词
- 点击搜索
- 验证搜索结果

---

## Punch Agent 自动化测试


punch-agent.spec.js


测试流程：

1. 打开本地页面
2. 输入今日工作记录
3. 点击提交
4. 验证页面是否显示提交内容

---

# AI辅助测试实验

当前实验主要关注：

### AI自动修复测试脚本

典型场景：

#### 元素定位失败

错误代码：


page.getByRole('button', { name: '提交123' })


AI修复：


page.getByRole('button', { name: /提交$/ })


---

#### Placeholder变化

错误代码：


page.getByPlaceholder('记录今天的工作121')


AI修复：


page.getByPlaceholder(/记录今天的工作/)


---

#### 断言错误

错误代码：


expect(page.locator('body')).toContainText('AI自动化测试123')


AI修复：


expect(page.locator('body')).toContainText('AI自动化测试')


---

# 实验意义

传统自动化测试：


脚本失败
↓
人工分析
↓
人工修改


AI辅助测试：


脚本失败
↓
AI分析
↓
AI生成修复方案
↓
自动修复


这种模式可以显著降低：

- 自动化测试维护成本
- UI变化带来的测试不稳定问题

---

# 局限性

目前实验仍然存在一些局限：

- AI修复依赖上下文信息
- 复杂UI变化仍需要人工判断
- 修复策略需要工程化约束

---

# 后续探索方向

未来计划继续探索：

- Self-healing UI Test（自愈测试）
- AI生成自动化测试
- Agent驱动的测试执行
- AI辅助测试分析
- RAG + 测试知识库

---

# 作者

AI测试工程实践记录

持续探索 **AI + 软件测试** 的结合方式。