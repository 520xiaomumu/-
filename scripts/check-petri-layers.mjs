#!/usr/bin/env node
/** 第 3 条门禁: 每块有 LAYER 目录, 且正文有 CORE / COMP 锚点; stem 仍是 core+宿主, hash 声明未漂. */
import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../colony.html', import.meta.url), 'utf8');
const expect = ['petri:agent', 'petri:ai', 'petri:bridge', 'petri:code', 'petri:plugin-manager', 'petri:porter', 'petri:ui-shell', 'petri:workflow'];

function findBlockTags(src) {
  const re = /<script(\s[^>]*type="colony\/petri"[^>]*)>([\s\S]*?)<\/script>/g;
  const out = [];
  let m;
  while ((m = re.exec(src))) {
    const head = /\/\*BLOCK\*\/([\s\S]*?)\/\*CODE\*\//.exec(m[2]);
    if (!head) throw new Error('块缺少 BLOCK/CODE 头');
    const manifest = JSON.parse(head[1].trim());
    out.push({ manifest, code: m[2].slice(head.index + head[0].length), attrs: m[1] });
  }
  return out;
}

const blocks = findBlockTags(html);
const ids = blocks.map(b => b.manifest.id);
if (JSON.stringify(ids) !== JSON.stringify(expect)) {
  throw new Error('块清单漂移: ' + ids.join(','));
}

const fail = [];
for (const b of blocks) {
  const c = b.code;
  if (!c.includes('LAYER 内核先、组件后')) fail.push(b.manifest.id + ' 缺 LAYER');
  if (!/CORE:[A-Za-z]/.test(c)) fail.push(b.manifest.id + ' 缺 CORE 锚点');
  if (!/COMP:(ui|edge|collab|shared|seed)/.test(c)) fail.push(b.manifest.id + ' 缺 COMP 锚点');
  if (/<\/script/i.test(c)) fail.push(b.manifest.id + ' 含字面闭合标签');
}

const stem = /<script id="stem">([\s\S]*?)<\/script>/.exec(html);
if (!stem) fail.push('缺 stem');
else {
  if (!stem[1].includes('stem纯函数核心')) fail.push('stem 缺 core 身份');
  if (!stem[1].includes('stem宿主层')) fail.push('stem 缺宿主层');
  if (stem[1].includes('LAYER 内核先、组件后')) fail.push('stem 被写入 Petri 分层(会改 hash); 分层只属于块');
}

const declared = /window\.__STEM_HASH="([^"]+)"/.exec(html);
if (!declared || declared[1] !== '14121d04') fail.push('Stem hash 声明漂离基准 14121d04');
if (!html.includes('STEM-LAYER core=')) fail.push('缺 stem 外侧分层说明(不得写入 stem 文本)');

// 门自检: 必败用例须红
let selfFail = false;
try {
  findBlockTags('<script type="colony/petri" data-id="x">nohead</script>');
} catch (e) { selfFail = /BLOCK/.test(e.message); }
if (!selfFail) fail.push('门自检失效: 缺头块未红');

if (fail.length) {
  console.error('FAIL\n' + fail.map(x => ' - ' + x).join('\n'));
  process.exit(1);
}
console.log('ok', ids.length, 'petri layered; stem hash 14121d04');
