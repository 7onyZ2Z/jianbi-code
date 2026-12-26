---
name: ponytail-help
description: "展示简笔的三档强度、七个命令、停用方法和默认配置。"
homepage: https://github.com/7onyZ2Z/jianbi-code
license: MIT
---

# 简笔 · 命令速查

直接用简体中文展示以下速查内容。仅展示，不执行命令或写入配置。

- `/ponytail lite` 先满足需求，再建议更小的做法。`/ponytail full` 为默认，优先最小完整改动。`/ponytail ultra` 先讨论需求中可以删除的部分。
- `/ponytail-review` 评审当前差异或指定 PR。`/ponytail-audit` 检查整个仓库。
- `/ponytail-debt` 汇总技术债。`/ponytail-gain` 展示英文上游测量。
- `/ponytail-task-to-pr` 仅供用户明确调用并授权推送和评审。`/ponytail-help` 显示帮助。
- `/ponytail off` 关闭，`/ponytail` 恢复。支持插件钩子的宿主可用 `/ponytail default lite|full|ultra|off` 设置下次启动级别。静态编辑器规则需单独停用。
- 中文版未启用可选看板。不要建议在未启用看板时导入历史会话。
- 在 Codex 插件中可使用 `$ponytail:ponytail-review` 等带命名空间的技能名。更新中文版时从 7onyZ2Z/jianbi-code 获取，不要自动覆盖用户的本地改动。
