-- Bagian 1 soal 1: membuat basis data dan menjalankan skema
-- Dijalankan sebagai postgres:
-- CREATE USER krs_user WITH PASSWORD '...';   (password tidak ditulis di sini)
-- CREATE DATABASE krs_209 OWNER krs_user;

-- Dijalankan dari terminal:
-- psql -U krs_user -d krs_209 -f schema.sql
-- psql -U krs_user -d krs_209 -f seed.sql

-- Pemeriksaan:
SELECT * FROM matkul;