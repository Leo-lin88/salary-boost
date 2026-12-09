# 涨薪顾问 — Salary Boost

一个面向个人求职辅导的 Agent Skill：从简历和用户补充中提取已确认的履历事实，深挖能力证据，对齐目标岗位，形成差距分析、STAR 面试叙事和可追溯报告。

它保留 Skill 形态，不假装是完整的 ATS 招聘系统，也不承诺自动判断真实市场薪资或保证涨薪结果。

## 使用场景

- 梳理经历和方法论，找出简历中没有说清楚的价值；
- 将已确认事实映射到目标岗位要求；
- 匹配强项、短板和可执行补强计划；
- 准备面试中的 30 秒叙事、STAR 案例和能力话术；
- 对市场或薪资结论保留来源、地区、岗位口径和检索日期。

## 技术形态

```text
真实简历 / 用户补充
  -> resume-wiki.json：事实卡片和确认状态
  -> experience interview：深挖经历、决策和个人贡献
  -> capability profile：能力画像和证据引用
  -> JD analysis：逐条岗位要求和强弱匹配
  -> structured web sources：网络信息来源记录
  -> Markdown / HTML report：可阅读交付物
```

模型负责访谈、归纳和表达；JSON 与脚本负责保存事实、约束结构和做确定性校验。校验通过不代表分析结论一定准确，仍需用户确认事实并人工复核来源。

## 完整流程

1. **读取简历**：支持 PDF、Word、Markdown 和纯文本。不要把截图、图片或未确认的 OCR 文本直接当作权威事实。
2. **生成履历 Wiki**：提取事实卡片，保留原文陈述、来源位置、补充来源和确认状态。
3. **用户确权**：只有用户确认或修正后，事实才可用于后续能力分析。
4. **经历深挖**：围绕高价值事实询问决策、阻力、个人贡献、可迁移方法和成果。
5. **能力画像**：每项优势必须关联事实 ID，并说明证据支持的范围。
6. **岗位对齐**：拆解目标岗位，逐条给出 strong、medium、weak 或 missing，关联履历事实。
7. **市场研究**：搜索到的薪资或趋势信息要保存来源、页面、时间、地区、岗位口径、支持主张和局限。
8. **报告交付**：Markdown 报告使用 `[F#]` 引用履历事实，使用 `[S#]` 引用研究来源；可根据需求再生成 HTML。

详细流程参考：[`skills/salary-boost/references/structured-workflow.md`](skills/salary-boost/references/structured-workflow.md)

## 安装（Claude Code）

```bash
git clone https://github.com/Leo-lin88/salary-boost.git
cp -r salary-boost/skills/salary-boost ~/.claude/skills/
```

重启或刷新 Claude Skills 后，输入：

```text
/salary-boost
```

## 结构化文件

履历事实格式：[`schemas/resume-wiki.schema.json`](schemas/resume-wiki.schema.json)

岗位分析和来源格式：[`schemas/job-analysis.schema.json`](schemas/job-analysis.schema.json)

示例：

- [`examples/resume-wiki.sample.json`](examples/resume-wiki.sample.json)
- [`examples/job-analysis.sample.json`](examples/job-analysis.sample.json)

示例文件只用于验证格式，不是真实简历或真实市场数据。

## 校验

校验脚本只使用 Python 标准库：

```bash
python3 scripts/validate-artifacts.py --type resume_wiki examples/resume-wiki.sample.json
python3 scripts/validate-artifacts.py --type job_analysis examples/job-analysis.sample.json
```

校验内容包括：

- 必需字段和版本；
- 唯一且格式正确的事实/来源 ID；
- 用户确认和来源类型；
- 日期格式；
- 岗位分析是否引用了已存在的事实和来源。

校验无法证明：简历事实真实、证据足够、市场来源可信、能力判断准确。

## 报告溯源要求

每条市场或薪资结论应尽量记录：

- 来源 URL；
- 标题和发布方；
- 发布日期和访问日期；
- 地区与岗位口径；
- 支持的具体主张；
- 页面信息、样本、方法或适用范围的局限。

没有可靠来源时，应明确说明“未找到可靠数据”，不能伪造来源、精确百分比或工资区间。

## 隐私

简历属于敏感个人信息。处理真实简历前，应说明：

- 当前 Agent 或模型可能会收到哪些简历内容；
- 本地保存文件不等于本地推理；
- 生成了哪些文件以及保存位置；
- 如何删除用户的原始简历、事实记录和报告。

不要把完整简历复制到市场研究记录中，也不要把推断未经确认就写成用户履历事实。

## 仓库结构

```text
salary-boost/
├── SKILL.md
├── README.md
├── schemas/
│   ├── resume-wiki.schema.json
│   └── job-analysis.schema.json
├── examples/
│   ├── resume-wiki.sample.json
│   └── job-analysis.sample.json
├── scripts/
│   └── validate-artifacts.py
└── skills/salary-boost/
    ├── SKILL.md
    └── references/
        ├── structured-workflow.md
        ├── phase1-decompress.md
        ├── phase2-abstract.md
        └── phase3-align.md
```
