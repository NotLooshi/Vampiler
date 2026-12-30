'use strict';
// Disposable date-fns 4.1.0 oracle. From the fixture, redirect stdout privately.
// No Vitest imports, discovery, execution, reporter or result files.
const path = require('node:path');
const fs = require('node:fs');
const ts = require(path.resolve('node_modules/typescript'));
const cases = [];
for (const file of fs.readdirSync('src', { recursive: true }).sort()) {
  if (path.basename(file) !== 'test.ts') continue;
  const name = 'src/' + file.replaceAll('\\', '/');
  const source = ts.createSourceFile(name, fs.readFileSync(name, 'utf8'), ts.ScriptTarget.Latest, true);
  if (source.parseDiagnostics.length) throw Error(name);
  function visit(node, suite, token) {
    if (ts.isIfStatement(node) && node.expression.getText(source) === 'typeof window !== "undefined"') {
      return visit(node.elseStatement, suite, token);
    }
    if (ts.isCallExpression(node)) {
      const method = node.expression.getText(source);
      const [title, callback] = node.arguments;
      if (method === 'describe') {
        if (!ts.isStringLiteralLike(title)) throw Error(name);
        return visit(callback.body, [...suite, title.text]);
      }
      if (['it', 'it.skip', 'dstOnly', 'fullICUOnly'].includes(method)) {
        let text = title.text;
        if (ts.isTemplateExpression(title) && title.templateSpans.length === 1) {
          const span = title.templateSpans[0];
          const expression = span.expression.getText(source);
          const value = ['tzName || "(unknown)"', 'tz || "(unknown)"'].includes(expression)
            ? Intl.DateTimeFormat().resolvedOptions().timeZone
            : expression === 'token' ? token : undefined;
          if (value === undefined) throw Error(name);
          text = title.head.text + value + span.literal.text;
        }
        if (typeof text !== 'string') throw Error(title.getText(source));
        cases.push([name, suite, text, method === 'it.skip', node.getStart(source)]);
        return;
      }
      if (method.endsWith('.forEach') && name === 'src/parse/test.ts') {
        let values = node.expression.expression;
        if (values.getText(source) === 'tokensToValidate') {
          values = node.parent.parent.statements.filter(ts.isVariableStatement)
            .flatMap(s => s.declarationList.declarations)
            .find(d => d.name.getText(source) === 'tokensToValidate').initializer;
        }
        for (const row of values.elements) {
          const first = row.elements[0];
          if (!ts.isStringLiteral(first)) throw Error(name);
          visit(title.body, suite, first.text);
        }
        return;
      }
    }
    ts.forEachChild(node, child => visit(child, suite, token));
  }
  visit(source, []);
}
process.stdout.write(JSON.stringify(cases));
