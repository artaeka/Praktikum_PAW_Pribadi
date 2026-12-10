"use client";
import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

const API = "http://localhost:8000/matkul";
const BATAS_SKS = 23; // 20 + B, B = 3 (NIM 209)

export default function Beranda() {
  const [daftar, setDaftar] = useState([]);
  const [status, setStatus] = useState("memuat"); // memuat | siap | gagal
  const [diambil, setDiambil] = useState([]); // kode yang diambil

  const [form, setForm] = useState({ kode: "", nama: "", sks: "3" });
  const [galat, setGalat] = useState({}); // pesan 422 per kolom
  const [pesan, setPesan] = useState(null); // { jenis, teks }

  async function muat() {
    try {
      const r = await fetch(API);
      if (!r.ok) throw new Error();
      setDaftar(await r.json());
      setStatus("siap");
    } catch {
      setStatus("gagal");
    }
  }

  useEffect(() => {
    muat();
  }, []);

  const total = daftar
    .filter((m) => diambil.includes(m.kode))
    .reduce((jumlah, m) => jumlah + m.sks, 0);

  function ubahAmbil(m) {
    if (diambil.includes(m.kode)) {
      setDiambil(diambil.filter((k) => k !== m.kode));
    } else if (total + m.sks <= BATAS_SKS) {
      setDiambil([...diambil, m.kode]);
    }
  }

  async function kirim(e) {
    e.preventDefault();
    setGalat({});
    setPesan(null);
    try {
      const r = await fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...form, sks: Number(form.sks) }),
      });
      if (r.status === 201) {
        setPesan({ jenis: "ok", teks: "Mata kuliah berhasil ditambahkan" });
        setForm({ kode: "", nama: "", sks: "3" });
        muat();
        return;
      }
      const body = await r.json();
      if (r.status === 422) {
        // detail[i].loc = ["body", "<kolom>"], detail[i].msg = pesan
        const g = {};
        for (const d of body.detail) {
          const kolom = d.loc[d.loc.length - 1];
          if (!g[kolom]) g[kolom] = d.msg;
        }
        setGalat(g);
      } else {
        setPesan({ jenis: "gagal", teks: body.detail }); // mis. 409
      }
    } catch {
      setPesan({ jenis: "gagal", teks: "Tidak bisa terhubung ke API" });
    }
  }

  return (
    <main>
      <h1>Mata kuliah</h1>
      <p>Total SKS: {total} / {BATAS_SKS}</p>

      {status === "memuat" && <p>Memuat...</p>}
      {status === "gagal" && <p role="alert">Gagal mengambil data dari API</p>}
      {status === "siap" &&
        daftar.map((m) => (
          <KartuMatkul
            key={m.kode}
            {...m}
            diambil={diambil.includes(m.kode)}
            nonaktif={!diambil.includes(m.kode) && total + m.sks > BATAS_SKS}
            onAmbil={() => ubahAmbil(m)}
          />
        ))}

      <h2>Tambah mata kuliah</h2>
      <form onSubmit={kirim}>
        {["kode", "nama", "sks"].map((k) => (
          <div key={k} style={{ marginBottom: 8 }}>
            <label>
              {k}:{" "}
              <input
                name={k}
                value={form[k]}
                onChange={(e) => setForm({ ...form, [k]: e.target.value })}
              />
            </label>
            {galat[k] && <small role="alert"> {galat[k]}</small>}
          </div>
        ))}
        <button type="submit">Tambah</button>
      </form>
      {pesan && (
        <p role={pesan.jenis === "gagal" ? "alert" : undefined}>{pesan.teks}</p>
      )}
    </main>
  );
}
