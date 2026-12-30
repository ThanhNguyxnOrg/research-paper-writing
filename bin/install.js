#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

const mode = process.argv[2];
if (mode !== undefined && mode !== 'claude' && mode !== 'codex') {
  console.error('Usage: research-paper-writing [claude|codex]');
  process.exit(1);
}

const source = path.resolve(__dirname, '..');
const target = path.join(
  process.cwd(),
  mode === 'codex'
    ? '.agents/skills/research-paper-writing'
    : '.claude/skills/research-paper-writing'
);

fs.rmSync(target, { recursive: true, force: true });
fs.mkdirSync(path.dirname(target), { recursive: true });
fs.cpSync(source, target, {
  recursive: true,
  filter: (src) => {
    const relative = path.relative(source, src);
    if (!relative) return true;
    const topLevel = relative.split(path.sep)[0];
    return !['node_modules', 'package.json', 'bin'].includes(topLevel);
  },
});
console.log('Installed to ' + target);
