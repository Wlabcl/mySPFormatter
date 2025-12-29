const { watch } = require('gulp');
const path = require('path');
const fs = require('fs');

/**
 * Map: file suffix → schema URL
 */
const SCHEMA_MAP = {
  '.column': 'https://developer.microsoft.com/json-schemas/sp/v2/column-formatting.schema.json',
  '.view': 'https://developer.microsoft.com/json-schemas/sp/v2/view-formatting.schema.json',
  '.row': 'https://developer.microsoft.com/json-schemas/sp/v2/row-formatting.schema.json',
  '.tile': 'https://developer.microsoft.com/json-schemas/sp/v2/tile-formatting.schema.json',
  '.board': 'https://developer.microsoft.com/json-schemas/sp/v2/board-formatting.schema.json',
  '.calendar': 'https://developer.microsoft.com/json-schemas/sp/v2/calendar-formatting.schema.json',
  '.form': 'https://developer.microsoft.com/json-schemas/sp/v2/form-formatting.schema.json',
  '.command-bar': 'https://developer.microsoft.com/json-schemas/sp/v2/command-bar-formatting.schema.json'
};


exports.default = function () {
  const watcher = watch(['formatting/**/*.format.json']);

  watcher.on('change', function (filePath) {
    const rel = path.relative('formatting', filePath);
    const outDir = path.join('dist', path.dirname(rel));
    fs.mkdirSync(outDir, { recursive: true });

    let json;
    try {
      json = JSON.parse(fs.readFileSync(filePath, 'utf8'));
    } catch {
      console.error('[ERROR] Invalid JSON:', filePath);
      return;
    }

    // если schema уже задан — ничего не делаем
    if (json.$schema) {
      console.log('[SKIP] $schema exists:', filePath);
      return;
    }

    // определяем тип formatting
    const match = Object.entries(SCHEMA_MAP)
      .find(([key]) => filePath.includes(key));

    if (!match) {
      console.log('[SKIP] Unknown type:', filePath);
      return;
    }

    const [suffix, schema] = match;
    const outName =
      path.basename(filePath).split(suffix)[0] + '.json';

    fs.writeFileSync(
      path.join(outDir, outName),
      JSON.stringify({ $schema: schema, ...json }, null, 2),
      'utf8'
    );

    console.log('[OK]', path.join(outDir, outName));
  });
};
