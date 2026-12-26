# 安装简笔

已经装过原版时，先停用同名插件。两者共用 `ponytail` 命令和部分配置，建议一次只启用一版。

## 不安装插件

把 [AGENTS.md](AGENTS.md) 合并到目标项目的规则文件。只需固定规则时，按原路径复制 [.cursor/rules/ponytail.mdc](.cursor/rules/ponytail.mdc)、[Copilot 规则](.github/copilot-instructions.md) 或 [其他通用规则](.agents/rules/ponytail.md)。常驻规则不受关闭命令控制。

## Claude Code

在客户端分别发送以下两条命令。生命周期钩子需要在非交互环境中可以找到 Node.js。

```text
/plugin marketplace add 7onyZ2Z/jianbi-code
/plugin install ponytail@jianbi-zh
```

重开会话，运行 `/ponytail-help`。本版加载模式钩子，保留可选看板源码，默认不启用该模块。

## Codex

支持插件管理的版本可以在终端运行以下命令。检查并信任你需要的钩子后新建会话。

```bash
codex plugin marketplace add 7onyZ2Z/jianbi-code
codex plugin add ponytail@jianbi-zh
```

也可只复制 [技能目录](skills/ponytail) 到目标项目的 `.agents/skills/ponytail`。手工安装技能不会自动加载插件钩子。

## 其他客户端

- Kimi Code 可使用 [.kimi-plugin](.kimi-plugin/plugin.json) 清单，千问类客户端可以直接使用 [中文规则](AGENTS.md) 或按支持情况导入 [扩展](gemini-extension.json)。
- OpenCode 对应 [.opencode](.opencode)，OpenClaw 对应 [.openclaw/skills](.openclaw/skills)。命令和文件名保持上游格式。
- Hermes 用户见 [启用说明](after-install.md)。请按所用宿主版本核对兼容性。

## 停用与卸载

会话里先用 `/ponytail off`。要彻底卸载，使用客户端插件管理器移除本插件，再移除手工复制的规则。保留自己的设置与其他插件。脚本和提示可在安装前逐项审阅。
