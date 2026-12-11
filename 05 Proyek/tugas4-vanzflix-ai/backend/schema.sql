CREATE TABLE kategori (
  id SERIAL PRIMARY KEY,
  nama VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE item (
  id SERIAL PRIMARY KEY,
  judul TEXT NOT NULL CHECK (char_length(trim(judul)) >= 2),
  kategori_id INT NOT NULL REFERENCES kategori(id) ON DELETE RESTRICT,
  sutradara TEXT,
  tahun_rilis INT CHECK (tahun_rilis BETWEEN 1888 AND 2100),
  rating NUMERIC(3, 1) CHECK (rating BETWEEN 0.0 AND 10.0)
);

