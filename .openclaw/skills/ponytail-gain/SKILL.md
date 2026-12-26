---
name: ponytail-gain
description: "展示 Ponytail 上游的基准数据及适用范围，区分上游测量与当前项目的实际效果。"
homepage: https://github.com/7onyZ2Z/jianbi-code
license: MIT
---

# 简笔 · 基准说明

只展示一次，不写文件，不切换模式。请用下表说明英文上游在 39 项任务、每项 5 次运行中的公开报告。对照组是相同模型未启用技能，结果按任务中位数计算几何平均。18 个任务有隐藏检查。

| 指标 | 未启用 | 启用上游 Ponytail |
| --- | --- | --- |
| 代码行数 | 100% | 47% |
| 输出词元 | 100% | 55% |
| 成本 | 100% | 74% |
| 用时 | 100% | 59% |
| 隐藏检查通过率 | 96% | 97% |
| 需要测试时提供测试 | 68% | 98% |

注明[上游基准报告](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/benchmarks/results/2026-10-07-agentic.md)的环境为 Claude Code 及 Opus 5.5。当前中文版本与其他模型尚无对应测量，不要据此声称本仓库节省了多少。可建议用 `/ponytail-debt` 统计真实标记，或 `/ponytail-audit` 定位具体可精简项。
