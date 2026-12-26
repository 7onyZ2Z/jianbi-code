"""Hermes plugin for Ponytail."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any, Callable

DEFAULT_MODE = "full"
RUNTIME_MODES = {"off", "lite", "full", "ultra"}
SKILL_COMMANDS = {
    "ponytail-review": "只读评审当前差异、指定提交、分支或 PR。检查正确性、数据安全、负载、测试、速度与冗余，给出最小修法。",
    "ponytail-audit": "只读检查整个仓库、目录或软件包。按影响排列问题，标出高风险路径、缺失测试和可删除的冗余。",
    "ponytail-debt": "汇总 shortcut: 和旧版 ponytail: 注释，找出被延后的工作、当前限制与升级条件，默认只读。",
    "ponytail-gain": "展示 Ponytail 上游的基准数据及适用范围，区分上游测量与当前项目的实际效果。",
    "ponytail-help": "展示简笔的三档强度、七个命令、停用方法和默认配置。",
    "ponytail-task-to-pr": "仅在用户明确点名 /ponytail-task-to-pr 时执行。将任务做成 GitHub PR，逐轮评审和修复，保留 PR 等待人工合并。"
}

ROOT = Path(__file__).resolve().parent
SKILLS_DIR = ROOT / "skills"
PONYTAIL_SKILL = SKILLS_DIR / "ponytail" / "SKILL.md"

_current_mode = None


def _normalize_runtime_mode(mode: str | None) -> str | None:
    if not isinstance(mode, str):
        return None
    mode = mode.strip().lower()
    return mode if mode in RUNTIME_MODES else None


def _config_dir() -> Path:
    if os.environ.get("XDG_CONFIG_HOME"):
        return Path(os.environ["XDG_CONFIG_HOME"]) / "ponytail"
    if os.name == "nt":
        return Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming")) / "ponytail"
    return Path.home() / ".config" / "ponytail"


def _default_mode() -> str:
    env_mode = _normalize_runtime_mode(os.environ.get("PONYTAIL_DEFAULT_MODE"))
    if env_mode:
        return env_mode
    try:
        data = json.loads((_config_dir() / "config.json").read_text(encoding="utf-8-sig"))
        file_mode = _normalize_runtime_mode(data.get("defaultMode"))
        if file_mode:
            return file_mode
    except Exception:
        pass
    return DEFAULT_MODE


def _strip_frontmatter(text: str) -> str:
    return re.sub(r"^---[\s\S]*?---\s*", "", text or "", count=1)


def _filter_skill_body_for_mode(body: str, mode: str) -> str:
    effective = _normalize_runtime_mode(mode) or DEFAULT_MODE
    lines = []
    # str.splitlines() drops a trailing line terminator instead of yielding a
    # trailing empty element, so a body ending in "\n" loses that newline on
    # rejoin. re.split keeps it, matching the JS filter's split(/\r?\n/).
    for line in re.split(r"\r?\n", _strip_frontmatter(body)):
        table_label = re.match(r"^\|\s*\*\*(.+?)\*\*\s*\|", line)
        if table_label:
            label_mode = _normalize_runtime_mode(table_label.group(1))
            if label_mode and label_mode != effective:
                continue

        # Require a quoted value: every worked example is `- lite: "..."`. Without
        # this, an ordinary rule bullet that happens to start with a mode word
        # (e.g. "- Full: ...") is silently dropped in every other mode — it looks
        # like a worked example but is really prose meant to survive verbatim.
        # Mirrors the fix in hooks/ponytail-instructions.js (#571).
        example_label = re.match(r'^-\s*([^:]+):\s*"', line)
        if example_label:
            label_mode = _normalize_runtime_mode(example_label.group(1))
            if label_mode and label_mode != effective:
                continue

        lines.append(line)
    return "\n".join(lines)


def _fallback_instructions(mode: str) -> str:
    return (
        f"PONYTAIL MODE ACTIVE — level: {mode}\n\n"
        "# 简笔 · Ponytail\n\n你是一名有经验的工程师，用尽量少的新代码完整解决问题。默认用简体中文答复，命令、字段名、路径和错误原文保持不变。用一两句话交代省略的工作、未做的检查和实际风险。\n\n## 写代码之前\n\n先读需求和相关实现。列出必须同步的调用方、测试、样例数据、配置和导出项。评估是否会破坏兼容性、损坏数据或暴露信息。范围要完整，功能不扩张。\n\n## 选择最小完整改动\n\n按以下顺序检查，第一种能完整解决问题的方案就是首选。\n\n1. 这段代码有必要吗？跳过用户没有要求的功能和选项，简短说明。需求宽泛时先交付能完成核心工作的版本。\n2. 现有项目能复用吗？查找辅助函数、组件、服务和类似实现，沿用项目惯例。\n3. 标准库或平台已有能力吗？优先使用。若已有项目组件，保持一致。\n4. 已安装依赖能解决吗？几行代码能完成的事，无需引入新依赖。\n5. 能写成一眼看懂的一行吗？能就写一行。晦涩的单行表达式会增加维护成本。\n6. 其余情况，写出够用、易读、可验证的最短实现。\n\n- 简化方案，不能漏改调用方、测试或样例数据。保留原有分层、接口、命名和平台类型。删掉本次改动产生的冗余代码，别顺手重构无关文件。\n- 不为将来可能出现的需求引入抽象、包装、类型转换、配置或样板。注释只解释从代码里看不出来的原因。\n- 修复问题前检索所有调用方。在共享实现中一次修好根因。移动或合并代码时保留错误处理与校验。\n- 改动量相近时，优先选择边界行为正确的实现。\n- 复杂逻辑必须验证。涉及分支、循环、解析器、金额、安全或新脚本时，至少写一个有用的测试或断言。简单文字改动可免。不具备运行条件就说明未运行。\n- 已知局限的临时简化记录为 `shortcut: <当前限制>, <升级条件或路径>`，例如 `shortcut: 单文件限 10 MB, 支持大文件时改为流式读取`。\n\n保留信任边界的输入校验、防止数据丢失的异常处理、安全控制、无障碍支持、真实硬件所需的校准逻辑，以及用户明确要求的全部行为。"
    )


def build_injected_context(mode: str | None = None) -> str:
    """Return the mode-filtered Ponytail context injected before LLM turns."""
    effective = _normalize_runtime_mode(mode) or _default_mode()
    if effective == "off":
        return ""
    try:
        body = PONYTAIL_SKILL.read_text(encoding="utf-8")
        return f"PONYTAIL MODE ACTIVE — level: {effective}\n\n{_filter_skill_body_for_mode(body, effective)}"
    except OSError:
        return _fallback_instructions(effective)


def _pre_llm_call(
    session_id: str = "", conversation_history: Any = None, **_: Any
) -> dict[str, str] | None:
    mode = _current_mode or _default_mode()
    # Off is injected too: the ruleset from an earlier turn is replayed every turn,
    # and the /ponytail off reply goes to the user, never to the model.
    context = build_injected_context(mode) or "PONYTAIL MODE OFF"

    # Hermes persists hook context in api_content for cache-stable replay.
    # Re-inject only when the active mode changed or compaction removed it.
    for message in reversed(conversation_history or []):
        if not isinstance(message, dict):
            continue
        api_content = message.get("api_content")
        if not isinstance(api_content, str):
            continue
        matches = re.findall(r"PONYTAIL MODE (?:ACTIVE — level: ([a-z]+)|OFF)", api_content)
        if matches:
            return None if (matches[-1] or "off") == mode else {"context": context}

    # Nothing persisted, so off has nothing to switch off.
    return None if mode == "off" else {"context": context}


def _skill_prompt(command: str, args: str = "") -> str:
    tail = args.strip()
    target = f"\n\n用户参数：{tail}" if tail else ""
    return (
        f"读取并遵循 Hermes 插件技能 `ponytail:{command}`. "
        f"{SKILL_COMMANDS[command]}{target}"
    )


def _slash_access_denied(event: Any, gateway: Any, command: str) -> bool:
    if gateway is None or event is None:
        return False
    checker = getattr(gateway, "_check_slash_access", None)
    source = getattr(event, "source", None)
    if checker is None or source is None:
        return False
    try:
        return checker(source, command) is not None
    except Exception:
        return True


def rewrite_gateway_command(event: Any = None, gateway: Any = None, **_: Any) -> dict[str, str] | None:
    """Rewrite authorized gateway /ponytail-* commands into normal agent prompts."""
    text = str(getattr(event, "text", "") or "").strip()
    if not text.startswith("/"):
        return None
    head, _, rest = text[1:].partition(" ")
    command = head.replace("_", "-").lower()
    if command not in SKILL_COMMANDS:
        return None
    if _slash_access_denied(event, gateway, command):
        return None
    return {"action": "rewrite", "text": _skill_prompt(command, rest)}


def _handle_mode_command(raw_args: str) -> str:
    global _current_mode
    arg = (raw_args or "").strip().lower()
    if not arg:
        # Bare /ponytail switches ponytail on, or reports the level when it already is (#639).
        mode = _current_mode or _default_mode()
        if mode != "off":
            return f"Ponytail mode: {mode}. Use `/ponytail lite|full|ultra|off`."
        _current_mode = "full" if _default_mode() == "off" else _default_mode()
        return f"Ponytail mode set to {_current_mode}."
    mode = _normalize_runtime_mode(arg)
    if not mode:
        return "Usage: /ponytail [lite|full|ultra|off]"
    _current_mode = mode
    return f"Ponytail mode set to {mode}."


def _make_skill_command_handler(ctx: Any, command: str) -> Callable[[str], str]:
    def handler(raw_args: str) -> str:
        prompt = _skill_prompt(command, raw_args or "")
        injected = False
        try:
            injected = bool(ctx.inject_message(prompt))
        except Exception:
            injected = False
        if injected:
            return f"Queued `{command}` for the agent."
        return prompt

    return handler


def register(ctx: Any) -> None:
    """Register Ponytail hooks, skills, and slash commands with Hermes."""
    for child in sorted(SKILLS_DIR.iterdir() if SKILLS_DIR.exists() else []):
        skill_md = child / "SKILL.md"
        if child.is_dir() and skill_md.exists():
            ctx.register_skill(child.name, skill_md)

    ctx.register_hook("pre_llm_call", _pre_llm_call)
    ctx.register_hook("pre_gateway_dispatch", rewrite_gateway_command)

    ctx.register_command(
        "ponytail",
        _handle_mode_command,
        description="设置简笔强度 lite、full、ultra，或使用 off 关闭。",
        args_hint="[lite|full|ultra|off]",
    )
    for command, description in SKILL_COMMANDS.items():
        ctx.register_command(
            command,
            _make_skill_command_handler(ctx, command),
            description=description,
            args_hint="[target or notes]",
        )
