import assert from "node:assert/strict";
import test from "node:test";
import { formatPair } from "./util.mjs";

test("formatPair formats two values", () => {
  assert.equal(formatPair("x", 1), "x:1");
});
