# AI 辅助数学建模工具集

## 概述

不同赛事对 AI 工具的规定不同，使用前应以当届官方规则为准。AI 可以辅助资料检索、代码编写和文字润色；模型假设、推导与结论仍由参赛者负责。

## 目录结构

```
ai-tools/
├── README.md                    ← 你在这里
├── prompts/                     # 提示词模板库
│   ├── stage-prompts.md         # 分阶段提示词（分析→建模→代码→写作）
│   └── anti-ai-writing.md       # 去 AI 化写作提示词与 20 条速查
├── skills/                      # Claude Code / Codex CLI Skill 配置
│   └── claude-skill.md          # 数学建模 Skill 安装与使用指南
└── workflow/                    # AI 辅助全流程
    └── ai-workflow.md           # 96小时 AI 辅助时间线与操作指南
```

## 快速开始

### 1. 安装数学建模 Skill（可选）

在项目根目录创建 `.claude/skills/math-modeling/SKILL.md`，让 Claude Code 在建模时读取该 Skill 的内容。

详见 [`skills/claude-skill.md`](skills/claude-skill.md)

### 2. 使用提示词模板

按竞赛阶段选用提示词：
- **选题阶段** → [`stage-prompts.md`](prompts/stage-prompts.md) 第 1 节
- **建模阶段** → 第 2 节
- **代码阶段** → 第 3 节
- **写作阶段** → 第 4 节
- **去 AI 味** → [`anti-ai-writing.md`](prompts/anti-ai-writing.md)

### 3. 使用限制

- 使用前查阅当届赛事官方规则；若赛事要求披露 AI 使用情况，按要求提交声明（工具、目的、范围）
- 模型假设、推导与结论由参赛者确认
- AI 生成的公式和代码需人工验证

## 同类开源项目

以下为外部项目，内容与维护状态以各自仓库为准：

- [mathmodel-skill](https://github.com/handsomeZR-netizen/mathmodel-skill)
- [MM-Agent](https://github.com/usail-hkust/LLM-MM-Agent)
- [categorical-meta-prompting](https://github.com/manutej/categorical-meta-prompting)

## 注意事项

- 不要把 AI 生成的段落直接复制到论文
- AI 生成的代码和公式需验证后再使用
- 参考文献需核对原文，不要编造引用
- 如赛事要求 AI 使用声明，按官方要求如实提交
