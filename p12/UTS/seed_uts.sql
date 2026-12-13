-- Data awal dari app/public/data/koleksi.json
INSERT INTO kategori (nama) VALUES
  ('Web'),
  ('Desain'),
  ('Aplikasi'),
  ('Data'),
  ('Mobile');

INSERT INTO proyek (kategori_id, judul, teknologi, tahun, tautan) VALUES
  ((SELECT id FROM kategori WHERE nama = 'Web'), 'WebGIS Rute Bus AKDP Tulungagung', 'PostGIS, FastAPI, Express.js, React, Leaflet', 2026, 'https://github.com/artaeka/Tubes_SIG'),
  ((SELECT id FROM kategori WHERE nama = 'Web'), 'Sistem Manajemen Aset IT', 'Laravel, MySQL', 2026, 'https://github.com/artaeka/asset-management'),
  ((SELECT id FROM kategori WHERE nama = 'Desain'), 'Prototipe Aplikasi Belajar Gamifikasi', 'Figma', 2026, 'https://www.figma.com/design/IoposZFRCB94L5ovkbNjMU/desain-interaksi?node-id=1669-162202&t=1fucSAzUkhTvYKb8-1'),
  ((SELECT id FROM kategori WHERE nama = 'Desain'), 'Mockup Screen SIM-NeuroHatta', 'Figma', 2025, 'https://www.figma.com/design/n9e5BIylg3HNyMgeIT0wSI/mockup-screen?node-id=0-1&t=3twZNDCrhk4qOWPW-1'),
  ((SELECT id FROM kategori WHERE nama = 'Web'), 'SISIPIN DISHUB Arsip Internal', 'Web, Basis Data', 2026, 'https://github.com/artaeka/Project-SISIPIN-DISHUB'),
  ((SELECT id FROM kategori WHERE nama = 'Aplikasi'), 'New Feed Simulator', 'Kotlin', 2026, 'https://github.com/artaeka/NewFeedSimulator'),
  ((SELECT id FROM kategori WHERE nama = 'Aplikasi'), 'MobileApp-Aplikasi Sederhana', 'Kotlin', 2026, 'https://github.com/artaeka/MyProfileApp'),
  ((SELECT id FROM kategori WHERE nama = 'Data'), 'Penghitung BMI', 'Python', 2026, 'https://github.com/artaeka/pemrograman_web_itera_123140209'),
  ((SELECT id FROM kategori WHERE nama = 'Data'), 'Katalog Kontak Sederhana', 'Python', 2026, 'https://github.com/artaeka/pemrograman_web_itera_123140209'),
  ((SELECT id FROM kategori WHERE nama = 'Data'), 'Generator Password Acak', 'Python', 2026, 'https://github.com/artaeka/pemrograman_web_itera_123140209');
