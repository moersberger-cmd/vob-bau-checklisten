import test from "node:test";
import assert from "node:assert/strict";
import { loadChecklisten, listIds, getCheckliste, findByGewerk } from "../checklisten.mjs";

test("loads all 7 VOB/DIN checklists", () => {
  const all = loadChecklisten();
  assert.equal(all.length, 7);
  assert.ok(listIds().includes("druck"));
  assert.ok(listIds().includes("vde"));
});

test("getCheckliste and findByGewerk work", () => {
  const druck = getCheckliste("druck");
  assert.ok(druck);
  assert.match(druck.norm, /DIN EN 1264-4/);
  const elektro = findByGewerk("Elektro");
  assert.equal(elektro.length, 1);
  assert.equal(elektro[0].id, "vde");
});
