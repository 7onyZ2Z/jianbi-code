# 简笔 · Jianbi

让 AI 做完一件事，少留下几层多余的代码。简笔把 [Ponytail](https://github.com/DietrichGebert/ponytail) 的七个技能、编辑器规则和模型提示改成简体中文，保留原有命令名。

**试试这句**

> 给价格列加人民币千分位显示，保留两位小数。项目已有 formatCurrency 函数，别改接口返回的金额类型。

简笔会先找已有的格式化函数和调用位置，再检查零值、负数、舍入及原始数据。你可以用评审模式追问「这次修改有没有不必要的封装？」。

## 按任务选入口

| 命令 | 用途 |
| --- | --- |
| [`/ponytail`](skills/ponytail/SKILL.md) | `lite` 给出精简选项，`full` 默认执行最小完整改动，`ultra` 先讨论哪些需求可以省去 |
| [`/ponytail-review`](skills/ponytail-review/SKILL.md) | 只读评审差异，按优先级说明具体后果和最小修法 |
| [`/ponytail-audit`](skills/ponytail-audit/SKILL.md) | 沿数据流检查仓库或目录，说明未覆盖范围 |
| [`/ponytail-debt`](skills/ponytail-debt/SKILL.md) | 查找 `shortcut:` 注释，整理临时方案及升级条件 |
| [`/ponytail-gain`](skills/ponytail-gain/SKILL.md) | 查看上游英文基准及其使用限制 |
| [`/ponytail-task-to-pr`](skills/ponytail-task-to-pr/SKILL.md) | 用户主动调用并授权后，推送分支、建立 PR、跟进评审，保留人工合并 |
| [`/ponytail-help`](skills/ponytail-help/SKILL.md) | 查看模式、口令和限制 |

## 使用方式

- **直接对话** 将 [中文规则](AGENTS.md) 贴到 DeepSeek、千问、Kimi 等模型的系统指令或新会话首条消息。普通聊天窗口只能处理你提供的内容。
- **支持技能的客户端** 从 [skills](skills) 导入所需子目录。若只需要评审，可以仅装 `ponytail-review`。
- **插件或编辑器** 见 [安装说明](INSTALL.md)。启用模式钩子后，发送 `/ponytail off` 可关闭，Node.js 钩子也识别单独一句“关闭简笔”或“恢复普通模式”。

## 中文版的边界

模式标记、路径、变量、`shortcut:` 等机器识别的部分保留原文。任务统计看板属于上游实验模块，当前 Claude Code 对其校验失败，中文插件默认不加载它。英文基准结果不代表国内模型上的实际节省量。

用 Node.js 22 和 Python 3.10 以上运行 `npm test`。`node scripts/check-rule-copies.js` 核对编辑器规则，`node scripts/build-openclaw-skills.js` 更新 OpenClaw 副本。

[上游版本与改动](NOTICE.md) · [MIT 许可](LICENSE)
