import { useState } from "react";

export default function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const upload = async () => {
    if (!file) return;

    setLoading(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append("file", file);

      const res = await fetch("http://localhost:8000/api/enhance", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) {
        throw new Error("Failed to enhance image");
      }

      const blob = await res.blob();
      setResult(URL.createObjectURL(blob));
    } catch (err) {
      setError(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: 40, fontFamily: "sans-serif" }}>
      <h1>LumiFix ✨</h1>

      <input
        type="file"
        accept="image/*"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <br /><br />

      <button onClick={upload} disabled={!file || loading}>
        {loading ? "Enhancing..." : "Enhance"}
      </button>

      {loading && <p>Processing your image…</p>}
      {error && <p style={{ color: "red" }}>{error}</p>}

      {result && (
        <div style={{ marginTop: 20 }}>
          <img src={result} alt="Enhanced result" width={400} />
        </div>
      )}
    </div>
  );
}
