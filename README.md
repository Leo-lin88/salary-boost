# 涨薪顾问 — Salary Boost

一个用于个人求职辅导的 Agent Skill：通过结构化访谈，从用户确认过的履历事实中挖掘能力证据，再对齐目标岗位，生成有依据、可追溯的求职分析与面试表达。它不是 ATS 筛选器，也不承诺自动判断“真实市场薪资”或保证涨薪结果。

## 适用场景

- 复盘个人经历，找出简历中没表达清楚的决策、方法和成果。
- 将已确认的履历事实映射到目标岗位要求。
- 整理差距、补强计划和面试 STAR 叙事。
- 有市场/薪资结论时，记录来源、地区、岗位口径和检索日期，便于用户复核。

## 核心流程

1. **事实整理**：读取简历，生成 `resume-wiki.json`；每条事实有稳定编号、原文位置、来源类型和确认状态。让用户校对并确认后，才能用于后续分析。
2. **经历深挖**：围绕高价值事实提问，记录用户补充与原始简历事实的区别；未经用户确认的推断不能写成事实。
3. **能力画像**：每项优势必须关联事实 ID；解释证据支持什么、不能推出什么。
4. **岗位对齐**：拆解 JD 为要求，逐条给出 strong/medium/weak/missing 及履历事实证据。匹配等级是辅导判断，不是客观招聘概率。
5. **WebSearch 研究**：薪资/趋势结论必须保留来源 ID、URL、标题/发布方、访问日期、已知发布日期、地区、岗位口径、支持的主张和局限。无可靠来源时明确说未找到，禁止伪造链接或把搜索摘要当作核实后的数据。
6. **校验与交付**：保存 JSON 结构化记录，用仓库脚本校验；再生成 Markdown 报告，正文用 `[F#]` 和 `[S#]` 引用事实与网页来源。

详细格式见 `skills/salary-boost/references/structured-workflow.md` 和 `schemas/`。示例材料仅用于测试，不是真实个人资料或市场数据。

## 校验

```bash
python3 scripts/validate-artifacts.py --type resume_wiki examples/resume-wiki.sample.json
python3 scripts/validate-artifacts.py --type job_analysis examples/job-analysis.sample.json
```

校验通过只表示结构和 ID 引用符合约定，不代表履历事实、网页来源或分析结论真实可靠。

## 隐私

简历是敏感个人信息。处理真实简历前说明：模型/搜索服务可能收到哪些内容；本地保存文件不等同于本地模型推理。只在用户指定目录创建必要文件，不把原始简历全文重复写入市场研究记录。交付时列出生成文件和删除方式。

## 安装（Claude Code）

```bash
git clone https://github.com/Leo-lin88/salary-boost.git
cp -r salary-boost/skills/salary-boost ~/.claude/skills/
```

重启或刷新 Skills 后使用 `/salary-boost`。
