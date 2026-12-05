"use client";
import { useEffect, useState } from "react";

type Matkul = { kode: string; nama: string; sks: number };
type Galat = Record<string, string>;

const API = "http://localhost:8000/matkul";

export default function Home() {
  const [data, setData] = useState<Matkul[]>([]);
  const [kode, setKode] = useState("");
  const [nama, setNama] = useState("");
  const [sks, setSks] = useState("");
  const [galat, setGalat] = useState<Galat>({});
  const [pesanUmum, setPesanUmum] = useState("");

  function muat() {
    fetch(API)
      .then((r) => r.json())
      .then(setData)
      .catch(() => setPesanUmum("Gagal memuat data"));
  }

  useEffect(() => {
    muat();
  }, []);

  async function kirim(e: React.FormEvent) {
    e.preventDefault();
    setGalat({});
    setPesanUmum("");

    const res = await fetch(API, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      // sks dikirim apa adanya (string) agar server yang memvalidasi
      body: JSON.stringify({
        kode,
        nama,
        sks: sks === "" ? null : isNaN(Number(sks)) ? sks : Number(sks),
      }),
    });

    if (res.status === 201) {
      setKode("");
      setNama("");
      setSks("");
      muat();
      return;
    }

    const body = await res.json();
    if (res.status === 422 && Array.isArray(body.detail)) {
      const baru: Galat = {};
      for (const d of body.detail) {
        const kolom = d.loc[d.loc.length - 1];
        baru[kolom] = d.msg;
      }
      setGalat(baru);
    } else {
      // 409 dan lainnya: detail berupa string
      setPesanUmum(String(body.detail));
    }
  }

  const merah = { color: "red", margin: "2px 0 8px", fontSize: 14 };

  return (
    <main style={{ padding: 24, maxWidth: 480 }}>
      <h1>Daftar Mata Kuliah</h1>

      <form onSubmit={kirim}>
        <div>
          <input placeholder="Kode (IF25-22014)" value={kode}
            onChange={(e) => setKode(e.target.value)} />
          {galat.kode && <p style={merah}>{galat.kode}</p>}
        </div>
        <div>
          <input placeholder="Nama" value={nama}
            onChange={(e) => setNama(e.target.value)} />
          {galat.nama && <p style={merah}>{galat.nama}</p>}
        </div>
        <div>
          <input placeholder="SKS" value={sks}
            onChange={(e) => setSks(e.target.value)} />
          {galat.sks && <p style={merah}>{galat.sks}</p>}
        </div>
        <button type="submit">Tambah</button>
        {pesanUmum && <p style={merah}>{pesanUmum}</p>}
      </form>

      <ul>
        {data.map((m) => (
          <li key={m.kode}>
            {m.kode} - {m.nama} ({m.sks} SKS)
          </li>
        ))}
      </ul>
    </main>
  );
}