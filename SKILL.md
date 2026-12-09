---
name: salary-boost
description: 从用户确认的履历事实中挖掘能力证据，深挖个人贡献，对齐目标岗位，并以可追溯来源支持求职结论。
version: 2.4.0
---

仓库级流程摘要：本项目是个人求职辅导 Agent Skill。实际安装包位于 `skills/salary-boost/`，请直接使用该目录中的 `SKILL.md`，其内附 Schema、示例、参考资料和校验脚本。

核心设计是不把模型的流畅表达误当成事实：先提取履历并由用户确认，再做能力抽象和岗位匹配；市场信息记录可复核来源。详细说明见 [`README.md`](README.md) 和 [`skills/salary-boost/references/structured-workflow.md`](skills/salary-boost/references/structured-workflow.md)。
