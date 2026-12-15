"use client";
import { useRef, useState } from "react";

const API = "http://localhost:8000";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [galat, setGalat] = useState("");
  const [kategori, setKategori] = useState("");
  const [poinTeks, setPoinTeks] = useState("");
  const [adaHasil, setAdaHasil] = useState(false);
  const kendali = useRef(null);

  async function ringkas() {
    if (teks.trim().length < 50) {
      setGalat("Teks terlalu pendek. Tulis minimal 50 karakter.");
      return;
    }
    kendali.current = new AbortController();
    setMemuat(true);
    setGalat("");
    setAdaHasil(false);
    try {
      const r = await fetch(`${API}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: kendali.current.signal,
      });
      if (!r.ok) {
        const err = new Error("status gagal");
        err.status = r.status;
        throw err;
      }
      const data = await r.json();
      setKategori(data.kategori);
      setPoinTeks(data.poin.join("\n"));
      setAdaHasil(true);
    } catch (e) {
      if (e.name === "AbortError") return; // dibatalkan pengguna, bukan galat
      if (e.status === 502 || e.status === 503) {
        setGalat("Layanan AI sedang bermasalah atau jawabannya tidak sesuai. Coba lagi beberapa saat lagi.");
      } else if (e.status === 422) {
        setGalat("Teks tidak valid. Panjangnya harus 50 sampai 4900 karakter.");
      } else {
        setGalat("Tidak bisa terhubung ke server. Pastikan FastAPI sudah berjalan.");
      }
    } finally {
      setMemuat(false);
    }
  }

  function batal() {
    kendali.current?.abort();
  }

  return (
    <main style={{ maxWidth: 720, margin: "2rem auto", padding: "0 1rem" }}>
      <h1>Ringkas pengumuman</h1>

      <label htmlFor="teks">Teks pengumuman</label>
      <textarea
        id="teks"
        rows={8}
        style={{ width: "100%", display: "block", margin: "0.5rem 0" }}
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        disabled={memuat}
      />

      <button onClick={ringkas} disabled={memuat}>
        Ringkas
      </button>
      {memuat && (
        <button onClick={batal} style={{ marginLeft: 8 }}>
          Batalkan
        </button>
      )}

      {memuat && (
        <p role="status">Meringkas, biasanya 5 sampai 15 detik...</p>
      )}

      {galat && (
        <p role="alert" style={{ color: "crimson" }}>
          {galat}
        </p>
      )}

      {adaHasil && (
        <section style={{ marginTop: "1.5rem" }}>
          <p>
            <strong>Dibuat AI, periksa sebelum dipakai</strong>
          </p>
          <p>Kategori: {kategori}</p>
          <label htmlFor="hasil">Ringkasan (boleh diedit)</label>
          <textarea
            id="hasil"
            rows={6}
            style={{ width: "100%", display: "block", marginTop: "0.5rem" }}
            value={poinTeks}
            onChange={(e) => setPoinTeks(e.target.value)}
          />
        </section>
      )}
    </main>
  );
}