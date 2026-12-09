// A typed-up document: a small Markdown subset, shown on screen and saved as a Word (.docx) file.

export function parse(text) {
  const blocks = [];
  let code = null;
  for (const raw of text.replace(/\r/g, '').split('\n')) {
    const line = raw.trim();
    let m;
    if (/^```/.test(line)) {                                            // a fenced block of code
      if (code) { blocks.push(code); code = null; } else code = { type: 'code', lines: [] };
      continue;
    }
    if (code) { code.lines.push(raw.replace(/\s+$/, '')); continue; }
    if (!line || /^-{3,}$/.test(line)) { blocks.push({ type: 'gap' }); continue; }
    if (line.startsWith('|')) {
      if (/^\|[\s:|-]+\|?$/.test(line)) continue;                       // the |---|---| divider
      const cells = line.replace(/^\||\|$/g, '').split('|').map((c) => c.trim());
      const last = blocks[blocks.length - 1];
      if (last?.type === 'table') last.rows.push(cells); else blocks.push({ type: 'table', rows: [cells] });
    } else if ((m = line.match(/^(#{1,6})\s+(.*)/))) blocks.push({ type: 'h', level: Math.min(3, m[1].length), text: m[2] });
    else if ((m = line.match(/^([-*•]|\d+[.)])\s+(.*)/))) {
      blocks.push({ type: 'li', marker: /\d/.test(m[1]) ? m[1] : '•', depth: raw.search(/\S/) >= 2 ? 1 : 0, text: m[2] });
    } else blocks.push({ type: 'p', text: line });
  }
  if (code) blocks.push(code);
  return blocks;
}

// split "a **bold** and *italic* word" into runs
const runs = (text) => text.split(/(\*\*.+?\*\*|\*[^*\s][^*]*?\*)/).filter(Boolean).map((t) => {
  if (t.length > 4 && t.startsWith('**') && t.endsWith('**')) return { t: t.slice(2, -2), bold: true };
  if (t.length > 2 && /^\*[^*]/.test(t) && t.endsWith('*')) return { t: t.slice(1, -1), italic: true };
  return { t };
});

export function titleOf(text, fallback) {
  const h = parse(text).find((b) => b.type === 'h');
  return h ? h.text.replace(/\*/g, '') : fallback;
}

/* ---------- on screen (text only ever goes in as text, never as markup) ---------- */
export function render(target, text) {
  const node = (tag, content) => {
    const e = document.createElement(tag);
    for (const r of runs(content || '')) {
      if (!r.bold && !r.italic) { e.append(r.t); continue; }
      const mark = document.createElement(r.bold ? 'strong' : 'em');
      mark.textContent = r.t;
      e.append(mark);
    }
    return e;
  };
  const out = [];
  let list = null;
  for (const b of parse(text)) {
    if (b.type !== 'li') list = null;
    if (b.type === 'code') {
      const pre = document.createElement('pre');
      pre.textContent = b.lines.join('\n');
      out.push(pre);
    } else if (b.type === 'h') out.push(node(`h${b.level + 1}`, b.text));
    else if (b.type === 'p') out.push(node('p', b.text));
    else if (b.type === 'li') {
      if (!list) { list = document.createElement('ul'); out.push(list); }
      const li = node('li', b.text);
      li.dataset.marker = b.marker;
      if (b.depth) li.className = 'sub-item';
      list.append(li);
    } else if (b.type === 'table') {
      const table = document.createElement('table');
      b.rows.forEach((row, i) => {
        const tr = table.insertRow();
        for (const cell of row) tr.append(node(i ? 'td' : 'th', cell));
      });
      out.push(table);
    }
  }
  target.replaceChildren(...out);
}

/* ---------- Word file ---------- */
const xml = (s) => s.replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const wRun = (t, bold, italic) => `<w:r>${bold || italic ? `<w:rPr>${bold ? '<w:b/>' : ''}${italic ? '<w:i/>' : ''}</w:rPr>` : ''}<w:t xml:space="preserve">${xml(t)}</w:t></w:r>`;
const wPara = (text, props = '', boldAll = false) => `<w:p>${props ? `<w:pPr>${props}</w:pPr>` : ''}${runs(text).map((r) => wRun(r.t, r.bold || boldAll, r.italic)).join('')}</w:p>`;
const MONO = '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/><w:sz w:val="20"/>';
const wCode = (line) => `<w:p><w:pPr><w:shd w:val="clear" w:color="auto" w:fill="F1E8DC"/><w:spacing w:after="0" w:line="260" w:lineRule="auto"/><w:ind w:left="284"/></w:pPr><w:r><w:rPr>${MONO}</w:rPr><w:t xml:space="preserve">${xml(line.replace(/^ +/, (sp) => ' '.repeat(sp.length)))}</w:t></w:r></w:p>`;

function body(text) {
  return parse(text).map((b) => {
    if (b.type === 'code') return b.lines.map(wCode).join('') + '<w:p/>';
    if (b.type === 'h') return wPara(b.text, `<w:pStyle w:val="Heading${b.level}"/>`);
    if (b.type === 'p') return wPara(b.text);
    if (b.type === 'li') return wPara(`${b.marker} ${b.text}`, `<w:spacing w:after="60"/><w:ind w:left="${b.depth ? 1080 : 567}" w:hanging="283"/>`);
    if (b.type !== 'table') return '';
    const cols = Math.max(...b.rows.map((r) => r.length)), width = Math.floor(9000 / cols);
    const border = ['top', 'left', 'bottom', 'right', 'insideH', 'insideV'].map((s) => `<w:${s} w:val="single" w:sz="4" w:color="A58C80"/>`).join('');
    const rows = b.rows.map((row, i) => `<w:tr>${[...Array(cols)].map((_, c) => `<w:tc><w:tcPr><w:tcW w:w="${width}" w:type="dxa"/></w:tcPr>${wPara(row[c] || '', '', i === 0)}</w:tc>`).join('')}</w:tr>`).join('');
    return `<w:tbl><w:tblPr><w:tblW w:w="9000" w:type="dxa"/><w:tblBorders>${border}</w:tblBorders></w:tblPr><w:tblGrid>${`<w:gridCol w:w="${width}"/>`.repeat(cols)}</w:tblGrid>${rows}</w:tbl><w:p/>`;
  }).join('');
}

const NS = 'http://schemas.openxmlformats.org';
const heading = (n, size) => `<w:style w:type="paragraph" w:styleId="Heading${n}"><w:name w:val="heading ${n}"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="240" w:after="120"/><w:outlineLvl w:val="${n - 1}"/></w:pPr><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia"/><w:color w:val="594038"/><w:sz w:val="${size}"/></w:rPr></w:style>`;

export function toDocx(text) {
  const head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>';
  return zip({
    '[Content_Types].xml': `${head}<Types xmlns="${NS}/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>`,
    '_rels/.rels': `${head}<Relationships xmlns="${NS}/package/2006/relationships"><Relationship Id="rId1" Type="${NS}/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>`,
    'word/_rels/document.xml.rels': `${head}<Relationships xmlns="${NS}/package/2006/relationships"><Relationship Id="rId1" Type="${NS}/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>`,
    'word/styles.xml': `${head}<w:styles xmlns:w="${NS}/wordprocessingml/2006/main"><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="22"/></w:rPr></w:style>${heading(1, 36)}${heading(2, 28)}${heading(3, 24)}</w:styles>`,
    'word/document.xml': `${head}<w:document xmlns:w="${NS}/wordprocessingml/2006/main"><w:body>${body(text)}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/></w:sectPr></w:body></w:document>`,
  });
}

/* ---------- a .docx is a zip; files are stored uncompressed ---------- */
const CRC = [...Array(256)].map((_, n) => { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c >>> 0; });
const crc32 = (bytes) => { let c = 0xffffffff; for (const b of bytes) c = CRC[(c ^ b) & 255] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };
function zip(files) {
  const enc = new TextEncoder(), parts = [], central = [];
  let offset = 0;
  const record = (fields) => {
    const view = new DataView(new ArrayBuffer(fields.reduce((a, [size]) => a + size, 0)));
    let at = 0;
    for (const [size, value] of fields) { if (size === 2) view.setUint16(at, value, true); else view.setUint32(at, value, true); at += size; }
    return new Uint8Array(view.buffer);
  };
  for (const [path, content] of Object.entries(files)) {
    const name = enc.encode(path), data = enc.encode(content);
    const common = [[2, 20], [2, 0x800], [2, 0], [2, 0], [2, 0x21], [4, crc32(data)], [4, data.length], [4, data.length], [2, name.length], [2, 0]];
    parts.push(record([[4, 0x04034b50], ...common]), name, data);
    central.push(record([[4, 0x02014b50], [2, 20], ...common, [2, 0], [2, 0], [2, 0], [4, 0], [4, offset]]), name);
    offset += 30 + name.length + data.length;
  }
  const size = central.reduce((a, p) => a + p.length, 0), count = central.length / 2;
  const end = record([[4, 0x06054b50], [2, 0], [2, 0], [2, count], [2, count], [4, size], [4, offset], [2, 0]]);
  return new Blob([...parts, ...central, end], { type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' });
}
