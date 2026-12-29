import assert from "node:assert/strict";
import test from "node:test";
import { formatPair, formatTriple } from "./util.mjs";

test("formatPair formats two values", () => {
  assert.equal(formatPair("x", 1), "x:1");
});

test("formatTriple formats three values", () => {
  assert.equal(formatTriple("a", "b", "c"), "a:b:c");
  assert.equal(formatTriple("x", 0, -1), "x:0:-1");
  assert.equal(formatTriple("", "", ""), "::");
});
