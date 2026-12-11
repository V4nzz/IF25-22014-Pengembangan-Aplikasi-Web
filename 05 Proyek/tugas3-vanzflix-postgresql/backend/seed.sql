INSERT INTO kategori (nama) VALUES
  ('Drama'),
  ('Animasi'),
  ('Horror'),
  ('Aksi'),
  ('Komedi');

INSERT INTO item (judul, kategori_id, sutradara, tahun_rilis, rating) VALUES
  ('Laskar Pelangi', (SELECT id FROM kategori WHERE nama = 'Drama'), 'Riri Riza', 2008, 7.9),
  ('Toy Story', (SELECT id FROM kategori WHERE nama = 'Animasi'), 'John Lasseter', 1995, 8.3),
  ('Pengabdi Setan', (SELECT id FROM kategori WHERE nama = 'Horror'), 'Joko Anwar', 2017, 7.6),
  ('Inside Out', (SELECT id FROM kategori WHERE nama = 'Animasi'), 'Pete Docter', 2015, 8.1),
  ('The Raid: Redemption', (SELECT id FROM kategori WHERE nama = 'Aksi'), 'Gareth Evans', 2011, 7.6),
  ('Coco', (SELECT id FROM kategori WHERE nama = 'Animasi'), 'Lee Unkrich', 2017, 8.4),
  ('Ngeri-Ngeri Sedap', (SELECT id FROM kategori WHERE nama = 'Komedi'), 'Bene Dion Rajagukguk', 2022, 8.0),
  ('Finding Nemo', (SELECT id FROM kategori WHERE nama = 'Animasi'), 'Andrew Stanton', 2003, 8.2),
  ('Mencuri Raden Saleh', (SELECT id FROM kategori WHERE nama = 'Aksi'), 'Angga Dwimas Sasongko', 2022, 8.1),
  ('Up', (SELECT id FROM kategori WHERE nama = 'Animasi'), 'Pete Docter', 2009, 8.3),
  ('Monster, Inc', (SELECT id FROM kategori WHERE nama = 'Animasi'), 'Pete Docter', 2001, 8.1),
  ('Agak Laen', (SELECT id FROM kategori WHERE nama = 'Komedi'), 'Muhadkly Acho', 2024, 8.2),
  ('Budi Pekerti', (SELECT id FROM kategori WHERE nama = 'Drama'), 'Wregas Bhanuteja', 2023, 7.9),
  ('WALL-E', (SELECT id FROM kategori WHERE nama = 'Animasi'), 'Andrew Stanton', 2008, 8.4),
  ('Ratatouille', (SELECT id FROM kategori WHERE nama = 'Animasi'), 'Brad Bird', 2007, 8.1);

