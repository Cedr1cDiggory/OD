#!/usr/bin/env node
"use strict";

const fs = require("fs");
const vm = require("vm");

if (process.argv.length < 3) {
  console.error("Usage: node tools/check_unit_inline_js.js <index.html> [...]");
  process.exit(2);
}

for (const path of process.argv.slice(2)) {
  const html = fs.readFileSync(path, "utf8");
  const match = html.match(/<script>([\s\S]*?)<\/script>/);
  if (!match) {
    throw new Error(`No inline script found in ${path}`);
  }
  new vm.Script(match[1], { filename: path });
  console.log(`JavaScript OK: ${path}`);
}
