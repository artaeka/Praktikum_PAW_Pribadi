import styles from "./kartu.module.css";

export default function KartuMatkul({ kode, nama, sks, diambil, onAmbil, nonaktif }) {
  return (
    <article className={styles.kartu}>
      <h3>{nama}</h3>
      <p>{kode} · {sks} SKS</p>
      <button onClick={onAmbil} disabled={nonaktif}>
        {diambil ? "Batal" : "Ambil"}
      </button>
    </article>
  );
}
