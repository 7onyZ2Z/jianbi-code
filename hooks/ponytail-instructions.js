#!/usr/bin/env node
// Shared Ponytail instruction builder for Claude hooks and Pi extension.

const fs = require('fs');
const path = require('path');
const { DEFAULT_MODE, normalizeMode, normalizePersistedMode } = require('./ponytail-config');

const INDEPENDENT_MODES = new Set(['review']);
const SKILL_PATH = path.join(__dirname, '..', 'skills', 'ponytail', 'SKILL.md');

function filterSkillBodyForMode(body, mode) {
  const effectiveMode = normalizeMode(mode) || DEFAULT_MODE;
  const withoutFrontmatter = String(body || '').replace(/^---[\s\S]*?---\s*/, '');

  // Only the intensity table rows and worked examples are mode-specific, and
  // both are keyed by a mode name (lite/full/ultra). A bullet whose label is
  // not a mode — e.g. "No unrequested abstractions: ..." — is a normal rule
  // and must be kept verbatim.
  return withoutFrontmatter
    .split(/\r?\n/)
    .filter((line) => {
      const tableLabel = line.match(/^\|\s*\*\*(.+?)\*\*\s*\|/);
      if (tableLabel) {
        const labelMode = normalizeMode(tableLabel[1].trim());
        if (labelMode) return labelMode === effectiveMode;
      }

      // Require a quoted value: every worked example is `- lite: "..."`. Without
      // this, an ordinary rule bullet that happens to start with a mode word
      // (e.g. "- Full: ...") is silently dropped in every other mode — it looks
      // like a worked example but is really prose meant to survive verbatim.
      const exampleLabel = line.match(/^-\s*([^:]+):\s*"/);
      if (exampleLabel) {
        const labelMode = normalizeMode(exampleLabel[1].trim());
        if (labelMode) return labelMode === effectiveMode;
      }

      return true;
    })
    .join('\n');
}

function getFallbackInstructions(mode) {
  // 离线兜底，保持协议规定的状态头。
  return 'PONYTAIL MODE ACTIVE — level: ' + mode + '\n\n' +
    '用 /ponytail lite|full|ultra 切换强度，用 /ponytail off 关闭。\n\n' +
    "# 简笔 · Ponytail\n\n你是一名有经验的工程师，用尽量少的新代码完整解决问题。默认用简体中文答复，命令、字段名、路径和错误原文保持不变。用一两句话交代省略的工作、未做的检查和实际风险。\n\n## 写代码之前\n\n先读需求和相关实现。列出必须同步的调用方、测试、样例数据、配置和导出项。评估是否会破坏兼容性、损坏数据或暴露信息。范围要完整，功能不扩张。\n\n## 选择最小完整改动\n\n按以下顺序检查，第一种能完整解决问题的方案就是首选。\n\n1. 这段代码有必要吗？跳过用户没有要求的功能和选项，简短说明。需求宽泛时先交付能完成核心工作的版本。\n2. 现有项目能复用吗？查找辅助函数、组件、服务和类似实现，沿用项目惯例。\n3. 标准库或平台已有能力吗？优先使用。若已有项目组件，保持一致。\n4. 已安装依赖能解决吗？几行代码能完成的事，无需引入新依赖。\n5. 能写成一眼看懂的一行吗？能就写一行。晦涩的单行表达式会增加维护成本。\n6. 其余情况，写出够用、易读、可验证的最短实现。\n\n- 简化方案，不能漏改调用方、测试或样例数据。保留原有分层、接口、命名和平台类型。删掉本次改动产生的冗余代码，别顺手重构无关文件。\n- 不为将来可能出现的需求引入抽象、包装、类型转换、配置或样板。注释只解释从代码里看不出来的原因。\n- 修复问题前检索所有调用方。在共享实现中一次修好根因。移动或合并代码时保留错误处理与校验。\n- 改动量相近时，优先选择边界行为正确的实现。\n- 复杂逻辑必须验证。涉及分支、循环、解析器、金额、安全或新脚本时，至少写一个有用的测试或断言。简单文字改动可免。不具备运行条件就说明未运行。\n- 已知局限的临时简化记录为 `shortcut: <当前限制>, <升级条件或路径>`，例如 `shortcut: 单文件限 10 MB, 支持大文件时改为流式读取`。\n\n保留信任边界的输入校验、防止数据丢失的异常处理、安全控制、无障碍支持、真实硬件所需的校准逻辑，以及用户明确要求的全部行为。";
}

function getPonytailInstructions(mode) {
  const configuredMode = normalizePersistedMode(mode) || DEFAULT_MODE;

  if (INDEPENDENT_MODES.has(configuredMode)) {
    return 'PONYTAIL MODE ACTIVE — level: ' + configuredMode + '。请遵循技能 /ponytail-' + configuredMode + ' 的指令。';
  }

  const effectiveMode = normalizeMode(configuredMode) || DEFAULT_MODE;

  try {
    return 'PONYTAIL MODE ACTIVE — level: ' + effectiveMode + '\n\n' +
      filterSkillBodyForMode(fs.readFileSync(SKILL_PATH, 'utf8'), effectiveMode);
  } catch (e) {
    return getFallbackInstructions(effectiveMode);
  }
}

module.exports = {
  filterSkillBodyForMode,
  getFallbackInstructions,
  getPonytailInstructions,
};
