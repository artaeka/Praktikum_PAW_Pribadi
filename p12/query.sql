-- Bagian 1 soal 1: membuat basis data dan menjalankan skema
-- Dijalankan sebagai postgres:
-- CREATE USER krs_user WITH PASSWORD '...';   (password tidak ditulis di sini)
-- CREATE DATABASE krs_209 OWNER krs_user;

-- Dijalankan dari terminal:
-- psql -U krs_user -d krs_209 -f schema.sql
-- psql -U krs_user -d krs_209 -f seed.sql

-- Pemeriksaan:
SELECT * FROM matkul;

-- Bagian 1 soal 2: tambah diri ke mahasiswa, ambil 3 mata kuliah (3 + (9 mod 3) = 3)
INSERT INTO mahasiswa (nim, nama) VALUES ('123140209', 'Arta Eka Yuly R');
INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  ((SELECT id FROM mahasiswa WHERE nim = '123140209'), (SELECT id FROM matkul WHERE kode = 'IF25-22014'), 3),
  ((SELECT id FROM mahasiswa WHERE nim = '123140209'), (SELECT id FROM matkul WHERE kode = 'IF25-22017'), 3),
  ((SELECT id FROM mahasiswa WHERE nim = '123140209'), (SELECT id FROM matkul WHERE kode = 'IF25-21012'), 3);

-- Bagian 1 soal 3: KRS lengkap semester 3 (JOIN tiga tabel)
SELECT mahasiswa.nama AS mahasiswa, matkul.kode, matkul.nama AS matkul, matkul.sks
FROM krs
JOIN mahasiswa ON mahasiswa.id = krs.mahasiswa_id
JOIN matkul ON matkul.id = krs.matkul_id
WHERE krs.semester = 3
ORDER BY mahasiswa.nama, matkul.nama;

-- Bagian 1 soal 4: total SKS per mahasiswa yang di atas 6
SELECT mahasiswa.nama, SUM(matkul.sks) AS total_sks
FROM krs
JOIN mahasiswa ON mahasiswa.id = krs.mahasiswa_id
JOIN matkul ON matkul.id = krs.matkul_id
GROUP BY mahasiswa.id, mahasiswa.nama
HAVING SUM(matkul.sks) > 6
ORDER BY total_sks DESC, mahasiswa.nama;