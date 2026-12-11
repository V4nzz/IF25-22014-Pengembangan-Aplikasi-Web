"use client";

import { useRef, useState } from "react";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [loading, setLoading] = useState(false);
  const [galat, setGalat] = useState("");
  const [kategori, setKategori] = useState("");
  const [poin, setPoin] = useState([]);
  const controllerRef = useRef(null);

  async function handleRingkas(e) {
    e.preventDefault();
    setGalat("");
    setLoading(true);

    const controller = new AbortController();
    controllerRef.current = controller;

    try {
      const res = await fetch("http://localhost:8000/ringkas", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: controller.signal,
      });

      if (!res.ok) {
        const errData = await res.json().catch(() => ({}));
        if (res.status === 502) {
          throw new Error(
            errData.detail || "Layanan AI sedang bermasalah (502). Coba beberapa saat lagi."
          );
        }
        if (res.status === 422) {
          throw new Error("Teks minimal 50 karakter dan maksimal 4400 karakter.");
        }
        throw new Error(errData.detail || `Permintaan gagal (status ${res.status}).`);
      }

      const data = await res.json();
      setKategori(data.kategori);
      setPoin(data.poin);
    } catch (err) {
      if (err.name === "AbortError") {
        // Pembatalan disengaja oleh pengguna; kembali ke keadaan awal tanpa pesan galat
        return;
      }
      setGalat(
        err.message === "Failed to fetch"
          ? "Gagal terhubung ke server FastAPI. Pastikan backend sedang berjalan."
          : err.message
      );
    } finally {
      setLoading(false);
      controllerRef.current = null;
    }
  }

  function handleBatal() {
    if (controllerRef.current) {
      controllerRef.current.abort();
    }
  }

  function handleUbahPoin(index, nilaiBaru) {
    setPoin((lama) => lama.map((item, idx) => (idx === index ? nilaiBaru : item)));
  }

  return (
    <main style={{ maxWidth: 680, margin: "2rem auto", padding: "0 1rem", fontFamily: "sans-serif" }}>
      <h1>Ringkas pengumuman</h1>

      <form onSubmit={handleRingkas}>
        <label htmlFor="teks-pengumuman" style={{ display: "block", marginBottom: 6 }}>
          Teks Pengumuman (50 - 4400 karakter)
        </label>
        <textarea
          id="teks-pengumuman"
          rows={6}
          style={{ width: "100%", padding: 8 }}
          value={teks}
          onChange={(e) => setTeks(e.target.value)}
          placeholder="Tempel teks pengumuman ITERA di sini..."
        />

        <div style={{ display: "flex", gap: 8, marginTop: 10 }}>
          <button type="submit" disabled={loading}>
            {loading ? "Meringkas..." : "Ringkas"}
          </button>

          {loading && (
            <button type="button" onClick={handleBatal}>
              Batalkan
            </button>
          )}
        </div>
      </form>

      {loading && (
        <p style={{ color: "#475569", marginTop: 10 }}>
          Sedang memproses ringkasan dengan AI (perkiraan waktu: ~2–5 detik)...
        </p>
      )}

      {galat && (
        <p role="alert" style={{ color: "#b91c1c", marginTop: 10, fontWeight: 600 }}>
          {galat}
        </p>
      )}

      {poin.length > 0 && (
        <section style={{ marginTop: 20, border: "1px solid #cbd5e1", padding: 14, borderRadius: 8 }}>
          <span
            style={{
              display: "inline-block",
              background: "#dbeafe",
              color: "#1e40af",
              padding: "2px 8px",
              borderRadius: 4,
              fontSize: 12,
              fontWeight: 700,
              marginBottom: 8,
            }}
          >
            Dibuat AI (bisa diedit)
          </span>

          <div style={{ marginBottom: 10 }}>
            <label htmlFor="kategori-hasil" style={{ display: "block", fontWeight: 600 }}>
              Kategori:
            </label>
            <input
              id="kategori-hasil"
              value={kategori}
              onChange={(e) => setKategori(e.target.value)}
              style={{ width: "100%", padding: 6, marginTop: 4 }}
            />
          </div>

          <div>
            <strong>Poin Ringkasan:</strong>
            {poin.map((p, idx) => (
              <textarea
                key={idx}
                rows={2}
                value={p}
                onChange={(e) => handleUbahPoin(idx, e.target.value)}
                style={{ width: "100%", padding: 6, marginTop: 6 }}
              />
            ))}
          </div>
        </section>
      )}
    </main>
  );
}
