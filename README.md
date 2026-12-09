# 涨薪顾问 — Salary Boost

一个面向个人求职辅导的 Agent Skill：从用户确认的履历事实中挖掘能力证据，深挖个人贡献，对齐目标岗位，并整理差距分析、STAR 面试叙事和可追溯报告。它是一个开源求职辅导思路，不是 ATS 招聘筛选器，也不预测录取概率或保证涨薪结果。

## 使用方式

将 Skill 目录整体复制到 Claude Code Skills 目录：

```bash
git clone https://github.com/Leo-lin88/salary-boost.git
cp -r salary-boost/skills/salary-boost ~/.claude/skills/
```

目录中已包含 `SKILL.md`、结构 Schema、校验脚本和示例。重新加载 Skills 后运行 `/salary-boost`。完整工作流见 [`skills/salary-boost/references/structured-workflow.md`](skills/salary-boost/references/structured-workflow.md)。

## 设计方法

```text
简历事实 -> 用户确认 -> 针对经历的深挖访谈
         -> 能力证据 -> JD 要求逐项匹配
         -> 可追溯市场资料 -> 面试话术与求职报告
```

- 先提取再分析，区分简历原文、用户补充和模型推断。
- 每条结论尽可能关联 `[F#]` 履历证据；未确认事实不作为确定结论。
- WebSearch 结果保存为 `[S#]` 来源记录，带链接、访问日期、岗位/地区口径和局限。
- 模型负责访谈和综合���断；JSON 保存事实和来源；脚本检查结构和跨文件引用。

## 结构化文件与校验

Schema 位于仓库根目录 `schemas/`，已安装 Skill 目录中也随附一份。示例位于 `examples/`，已安装 Skill 内也附有可直接运行的样例。

从仓库根目录运行：

```bash
python3 scripts/validate-artifacts.py --type resume_wiki examples/resume-wiki.sample.json
python3 scripts/validate-artifacts.py --type material_library --facts examples/resume-wiki.sample.json examples/material-library.sample.json
python3 scripts/validate-artifacts.py --type job_analysis --facts examples/resume-wiki.sample.json examples/job-analysis.sample.json
```

校验可确认字段、ID 和关联事实格式有效；不能证明履历真实、网页可信或分析正确。Job analysis 和素材库必须传入事实文件，且只能引用用户已确认或修正的事实。

## 隐私

简历是敏感信息。模型/搜索提供方可能收到用于分析的内容；本地保存文件不代表使用本地模型。处理前说明模型路由、保存位置和删除方法。只在用户指定的工作目录保存必要文件，不在市场研究资料中重复存储完整简历。

## 仓库结构

```text
salary-boost/
├── README.md
├── SKILL.md                         仓库级流程说明
├── schemas/                         JSON Schema
├── examples/                        脱敏演示结构
├── scripts/validate-artifacts.py    结构与证据引用校验
└── skills/salary-boost/             可整体安装的 Skill 包
    ├── SKILL.md
    ├── skill.json
    ├── schemas/
    ├── scripts/
    ├── examples/
    └── references/
```
