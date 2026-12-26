const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { getPonytailInstructions, getFallbackInstructions } = require('../hooks/ponytail-instructions');
const { isDeactivationCommand } = require('../hooks/ponytail-config');
const root = path.join(__dirname, '..');
test('中文停用口令只在整句匹配时生效', () => {
  for (const s of ['关闭简笔。', '恢复普通模式！', 'stop ponytail']) assert.ok(isDeactivationCommand(s));
  assert.equal(isDeactivationCommand('请添加一个关闭简笔的按钮'), false);
});
test('模式内容、后备提示和指令载体为中文', () => {
  for (const mode of ['lite', 'full', 'ultra']) {
    const s = getPonytailInstructions(mode);
    assert.ok(s.includes('| **' + mode + '** |'));
    assert.equal(s.match(/^\| \*\*(lite|full|ultra)\*\*/gm).length, 1);
    assert.ok(getFallbackInstructions(mode).includes('校验'));
  }
  for (const name of fs.readdirSync(path.join(root, 'skills')).filter(n => n.startsWith('ponytail'))) {
    for (const file of ['skills/' + name + '/SKILL.md', 'commands/' + name + '.toml', '.opencode/command/' + name + '.md']) {
      assert.match(fs.readFileSync(path.join(root, file), 'utf8'), /[\u4e00-\u9fff]{4}/u);
    }
  }
});
