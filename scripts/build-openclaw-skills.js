#!/usr/bin/env node
// Generate the OpenClaw / ClawHub skill package (.openclaw/skills/) from the
// canonical skills/. OpenClaw skills are SKILL.md (frontmatter + body), the same
// format ponytail already uses, with one difference: `description` must be a
// single line under 160 chars. The canonical descriptions are long (tuned for
// Claude's skill picker), so each ships a short one here. The body is copied
// verbatim from skills/<name>/SKILL.md so the ruleset never drifts; only the
// frontmatter is rewritten.
//
// Run:  node scripts/build-openclaw-skills.js
// tests/openclaw-skills.test.js fails if the committed copies are stale.

const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..');
const HOMEPAGE = 'https://github.com/7onyZ2Z/jianbi-code';

const DESCRIPTIONS = {
  "ponytail": "写代码、修复、重构或选依赖时，优先复用已有能力。适合“少写点”“别过度设计”“最简单的方案”等要求。",
  "ponytail-review": "只读评审当前差异、指定提交、分支或 PR。检查正确性、数据安全、负载、测试、速度与冗余，给出最小修法。",
  "ponytail-audit": "只读检查整个仓库、目录或软件包。按影响排列问题，标出高风险路径、缺失测试和可删除的冗余。",
  "ponytail-debt": "汇总 shortcut: 和旧版 ponytail: 注释，找出被延后的工作、当前限制与升级条件，默认只读。",
  "ponytail-gain": "展示 Ponytail 上游的基准数据及适用范围，区分上游测量与当前项目的实际效果。",
  "ponytail-help": "展示简笔的三档强度、七个命令、停用方法和默认配置。",
  "ponytail-task-to-pr": "仅在用户明确点名 /ponytail-task-to-pr 时执行。将任务做成 GitHub PR，逐轮评审和修复，保留 PR 等待人工合并。"
};

const NAMES = Object.keys(DESCRIPTIONS);

function sourceBody(name) {
  const src = fs.readFileSync(path.join(ROOT, 'skills', name, 'SKILL.md'), 'utf8').replace(/\r\n/g, '\n');
  const fm = src.match(/^---\n[\s\S]*?\n---\n?/);
  if (!fm) throw new Error(`skills/${name}/SKILL.md has no frontmatter`);
  return src.slice(fm[0].length);
}

function render(name) {
  const desc = DESCRIPTIONS[name];
  if (desc.length > 160 || desc.includes('\n') || desc.includes('"')) {
    throw new Error(`description for ${name} must be one line, no quotes, under 160 chars`);
  }
  const frontmatter =
    `---\nname: ${name}\ndescription: "${desc}"\nhomepage: ${HOMEPAGE}\nlicense: MIT\n---\n`;
  return frontmatter + sourceBody(name);
}

function outPath(name) {
  return path.join(ROOT, '.openclaw', 'skills', name, 'SKILL.md');
}

module.exports = { DESCRIPTIONS, NAMES, render, outPath, sourceBody };

if (require.main === module) {
  for (const name of NAMES) {
    const p = outPath(name);
    fs.mkdirSync(path.dirname(p), { recursive: true });
    fs.writeFileSync(p, render(name));
    console.log('wrote', path.relative(ROOT, p).replace(/\\/g, '/'));
  }
}
