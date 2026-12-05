#!/usr/bin/env node
"use strict";

const { spawnSync } = require("node:child_process");
const path = require("node:path");

const sessionScript = path.resolve(__dirname, "..", "..", "src", "session.py");
const requested = process.argv.slice(2);
const candidates = process.env.PYTHON
  ? [[process.env.PYTHON, []]]
  : process.platform === "win32"
    ? [["py", ["-3"]], ["python", []]]
    : [["python3", []], ["python", []]];

let python = null;
for (const [command, prefix] of candidates) {
  const probe = spawnSync(command, [...prefix, "--version"], { encoding: "utf8" });
  if (!probe.error && probe.status === 0) {
    python = [command, prefix];
    break;
  }
}

if (!python) {
  console.error("What happened? Python was not found.");
  console.error("Why? ai-platform-learning requires Python 3.11 or newer.");
  console.error("What should I do now? Install Python 3.11+, then rerun npx ai-platform-learning.");
  process.exit(1);
}

const [command, prefix] = python;
const result = spawnSync(command, [...prefix, sessionScript, ...requested], { stdio: "inherit" });
if (result.error) {
  console.error(`Failed to start Python: ${result.error.message}`);
  process.exit(1);
}
process.exit(result.status === null ? 1 : result.status);
