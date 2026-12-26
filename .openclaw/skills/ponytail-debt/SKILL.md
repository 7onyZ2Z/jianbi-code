---
name: ponytail-debt
description: "汇总 shortcut: 和旧版 ponytail: 注释，找出被延后的工作、当前限制与升级条件，默认只读。"
homepage: https://github.com/7onyZ2Z/jianbi-code
license: MIT
---

# 简笔 · 技术债清单

扫描受版本控制或未被忽略的源码，略过依赖、构建产物、缓存和 .git。

`git grep --no-index --exclude-standard -nE '(#|//|/[*]) ?(shortcut|ponytail):'`

按语言补全注释前缀。若用户指定标记，例如 `/ponytail-debt TODO`，按字面值查找该词。排除说明文档中的提及、键盘快捷键和无关命中。

按文件分组，每个标记一行，列出 `文件:行号`、作了什么简化、现有限制、何时升级和替代办法。优先照录注释。缺少升级条件的标为 `no-trigger`。需要负责人时用 `git blame -L<行号>,<行号> -- <路径>` 核对。

结尾给出标记总数和缺少条件的数量。未找到时直说。除非用户明确要求写入文件，否则只输出结果，不修改会话模式。
