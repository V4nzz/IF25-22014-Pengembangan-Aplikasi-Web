-- 1. Buat basis data krs_123140094
CREATE DATABASE krs_123140094;

-- Setelah membuat DB, jalankan di terminal:
-- psql -d krs_123140094 -f schema.sql
-- psql -d krs_123140094 -f seed.sql

-- 2. Tambahkan data diri ke tabel mahasiswa, lalu ambil tiga mata kuliah lewat INSERT ke krs (semester 3)
INSERT INTO mahasiswa (nim, nama)
VALUES ('123140094', 'Ivan Nandira Mangunang');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES
  ((SELECT id FROM mahasiswa WHERE nim = '123140094'), 1, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '123140094'), 2, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '123140094'), 3, 3);

-- 3. Query KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT
  m.nim,
  m.nama AS nama_mahasiswa,
  mk.kode,
  mk.nama AS nama_matkul,
  mk.sks,
  k.semester
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
WHERE k.semester = 3
ORDER BY m.nama, mk.nama;

-- 4. Query total SKS per mahasiswa yang di atas 6, dengan GROUP BY dan HAVING
SELECT
  m.nim,
  m.nama,
  SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;
