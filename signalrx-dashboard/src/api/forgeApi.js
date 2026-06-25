const API_BASE = "http://127.0.0.1:8080/api/forge";

export async function generateForgeRecords(payload) {
  const res = await fetch(`${API_BASE}/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || "Forge generation failed");
  }

  return res.json();
}

export function downloadForgeCSV() {
  window.open(`${API_BASE}/export/csv`, "_blank");
}

export function downloadForgeJSONL() {
  window.open(`${API_BASE}/export/jsonl`, "_blank");
}