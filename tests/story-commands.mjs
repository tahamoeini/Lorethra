import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import ts from "typescript";

const source = await readFile(new URL("../frontend/src/storyCommands.ts", import.meta.url), "utf8");
const { outputText, diagnostics = [] } = ts.transpileModule(source, {
  compilerOptions: { module: ts.ModuleKind.ES2022, target: ts.ScriptTarget.ES2022 },
  reportDiagnostics: true,
});
const errors = diagnostics.filter((diagnostic) => diagnostic.category === ts.DiagnosticCategory.Error);
assert.equal(errors.length, 0, "story command parser transpiles without diagnostics");
const module = await import(`data:text/javascript;base64,${Buffer.from(outputText).toString("base64")}`);

for (const value of ["@teller fixthis the gate was already open", "@teller fix this the gate was already open", "@teller fix the gate was already open"]) {
  assert.deepEqual(module.parseTellerFixCommand(value), {
    kind: "fix",
    correction: value.slice(value.toLowerCase().indexOf("the gate")),
  });
}
for (const value of ["@teller fix", "@teller fixthis", "@teller fix this"]) {
  assert.deepEqual(module.parseTellerFixCommand(value), { kind: "empty" });
}
assert.equal(module.parseTellerFixCommand("I fix this in the story"), null);

assert.deepEqual(module.parseStoryImageCommand("@create-image"), { kind: "image", prompt: null });
assert.deepEqual(module.parseStoryImageCommand("@create-image a moonlit courtyard"), {
  kind: "image",
  prompt: "a moonlit courtyard",
});
assert.deepEqual(module.parseStoryImageCommand("@create-image --local a moonlit courtyard"), {
  kind: "image",
  prompt: "a moonlit courtyard",
});
assert.deepEqual(module.parseStoryImageCommand("@create-image --cloud a moonlit courtyard"), {
  kind: "unsupported-option",
});
assert.deepEqual(module.parseStoryImageCommand("@create-image --local --cloud a moonlit courtyard"), {
  kind: "unsupported-option",
});
assert.deepEqual(module.parseStoryImageCommand("@create-image a dramatic --cloudy sky"), {
  kind: "image",
  prompt: "a dramatic --cloudy sky",
});
assert.equal(module.parseStoryImageCommand("continue through the gate"), null);

for (const value of [
  "@create-video a quiet forest at dawn",
  "@create-video --first scene-start --last scene-end",
  "@create-video --first scene-start --last scene-end the bridge collapses",
]) {
  assert.equal(module.isStoryVideoCommand(value), true);
}
assert.equal(module.isStoryVideoCommand("@create-videoX is just a story word"), false);
assert.equal(module.isStoryVideoCommand("Continue through the gate"), false);

console.log("Story command parsing passed.");
