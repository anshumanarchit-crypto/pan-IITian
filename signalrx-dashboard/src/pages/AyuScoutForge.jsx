import { useState } from "react";
import {
  generateForgeRecords,
  downloadForgeCSV,
  downloadForgeJSONL,
} from "../api/forgeApi";

export default function AyuScoutForge() {
  const [form, setForm] = useState({
    drug: "Metformin",
    condition: "Type 2 Diabetes",
    language: "English",
    platform: "Reddit",
    severity: "Moderate",
    records: 1,
  });

  const [records, setRecords] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  function handleChange(e) {
    setForm({
      ...form,
      [e.target.name]:
        e.target.name === "records" ? Number(e.target.value) : e.target.value,
    });
  }

  async function handleGenerate() {
    try {
      setLoading(true);
      setError("");
      const data = await generateForgeRecords(form);
      setRecords(data.records || []);
    } catch (err) {
      setError(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ padding: "28px", background: "#f8fafc", minHeight: "100vh" }}>
      <h1 style={{ fontSize: "32px", fontWeight: "800" }}>
        AyuScout Forge AI
      </h1>

      <p style={{ marginBottom: "24px", color: "#475569" }}>
        Realistic Patient Experience Simulation Engine
      </p>

      <div
        style={{
          background: "white",
          padding: "20px",
          borderRadius: "14px",
          display: "grid",
          gap: "12px",
          maxWidth: "520px",
          boxShadow: "0 2px 10px rgba(0,0,0,0.08)",
        }}
      >
        <input name="drug" value={form.drug} onChange={handleChange} />
        <input name="condition" value={form.condition} onChange={handleChange} />
        <input name="language" value={form.language} onChange={handleChange} />
        <input name="platform" value={form.platform} onChange={handleChange} />
        <input name="severity" value={form.severity} onChange={handleChange} />
        <input
          name="records"
          type="number"
          min="1"
          max="10"
          value={form.records}
          onChange={handleChange}
        />

        <button
          onClick={handleGenerate}
          disabled={loading}
          style={{
            padding: "12px",
            background: "#2563eb",
            color: "white",
            border: "none",
            borderRadius: "10px",
            fontWeight: "700",
            cursor: "pointer",
          }}
        >
          {loading ? "Generating..." : "Generate Synthetic Patient Data"}
        </button>
      </div>

      {error && (
        <p style={{ color: "red", marginTop: "18px" }}>
          {error}
        </p>
      )}

      {records.length > 0 && (
        <div style={{ marginTop: "24px" }}>
          <button onClick={downloadForgeCSV}>Download CSV</button>
          <button onClick={downloadForgeJSONL} style={{ marginLeft: "10px" }}>
            Download JSONL
          </button>
        </div>
      )}

      <div style={{ marginTop: "24px", display: "grid", gap: "16px" }}>
        {records.map((record) => (
          <div
            key={record.id}
            style={{
              background: "white",
              padding: "20px",
              borderRadius: "14px",
              boxShadow: "0 2px 10px rgba(0,0,0,0.08)",
            }}
          >
            <h2>{record.id}</h2>
            <p>{record.patient_post}</p>

            <p><b>Symptoms:</b> {record.symptoms?.join(", ")}</p>
            <p><b>Adverse Events:</b> {record.suspected_adverse_events?.join(", ")}</p>
            <p><b>Severity:</b> {record.severity}</p>
            <p><b>Causality:</b> {record.causality}</p>

            <hr />

            <p><b>Medical Score:</b> {record.medical_score}</p>
            <p><b>Realism Score:</b> {record.realism_score}</p>
            <p><b>Hallucination Score:</b> {record.hallucination_score}</p>
            <p><b>PII Score:</b> {record.pii_score}</p>
            <p><b>Final Quality:</b> {record.quality_score}/100</p>
            <p><b>Export Ready:</b> {record.export_ready ? "Yes" : "No"}</p>
            <p><b>Repaired:</b> {record.repaired ? "Yes" : "No"}</p>
          </div>
        ))}
      </div>
    </div>
  );
}