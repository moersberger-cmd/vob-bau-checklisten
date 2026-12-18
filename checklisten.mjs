import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const DATA_PATH = join(__dirname, "checklisten.json");

export function loadChecklisten() {
  return JSON.parse(readFileSync(DATA_PATH, "utf8"));
}

export function listIds() {
  return loadChecklisten().map((item) => item.id);
}

export function getCheckliste(checklistId) {
  const needle = String(checklistId || "").trim().toLowerCase();
  return loadChecklisten().find((item) => item.id.toLowerCase() === needle) ?? null;
}

export function findByGewerk(query) {
  const q = String(query || "").trim().toLowerCase();
  if (!q) return loadChecklisten();
  return loadChecklisten().filter(
    (item) =>
      (item.gewerk || "").toLowerCase().includes(q) ||
      (item.folgegewerk || "").toLowerCase().includes(q) ||
      (item.titel || "").toLowerCase().includes(q) ||
      (item.norm || "").toLowerCase().includes(q)
  );
}
