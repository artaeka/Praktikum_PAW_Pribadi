-- Portofolio Proyek: kategori dan proyek (item)
CREATE TABLE kategori (
  id   SERIAL PRIMARY KEY,
  nama VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE proyek (
  id          SERIAL PRIMARY KEY,
  kategori_id INT NOT NULL REFERENCES kategori(id) ON DELETE RESTRICT,
  judul       VARCHAR(150) NOT NULL CHECK (length(trim(judul)) > 0),
  teknologi   TEXT,
  tahun       INT CHECK (tahun BETWEEN 2000 AND 2100),
  tautan      TEXT,
  dibuat_pada TIMESTAMP NOT NULL DEFAULT now()
);

CREATE INDEX idx_proyek_kategori ON proyek (kategori_id);
