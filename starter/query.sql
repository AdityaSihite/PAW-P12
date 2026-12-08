-- 1. Buat basis data dan jalankan skema serta data awal
CREATE DATABASE krs_123140114;
\c krs_123140114
\i schema.sql
\i seed.sql

-- 2. Tambahkan diri sendiri ke tabel mahasiswa, lalu ambil 3 mata kuliah semester 3 ke krs
INSERT INTO mahasiswa (nim, nama)
VALUES ('123140114', 'Aditya Hot Martua Sihite');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES
  ((SELECT id FROM mahasiswa WHERE nim = '123140114'), (SELECT id FROM matkul WHERE kode = 'IF25-22014'), 3),
  ((SELECT id FROM mahasiswa WHERE nim = '123140114'), (SELECT id FROM matkul WHERE kode = 'IF25-22017'), 3),
  ((SELECT id FROM mahasiswa WHERE nim = '123140114'), (SELECT id FROM matkul WHERE kode = 'IF25-21012'), 3);

-- 3. Query KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT
    m.nim,
    m.nama AS nama_mahasiswa,
    mk.kode AS kode_matkul,
    mk.nama AS nama_matkul,
    mk.sks,
    k.semester
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
WHERE k.semester = 3
ORDER BY m.nim, mk.kode;

-- 4. Query total SKS per mahasiswa yang di atas 6, dengan GROUP BY dan HAVING
SELECT
    m.nim,
    m.nama AS nama_mahasiswa,
    SUM(mk.sks) AS total_sks
FROM mahasiswa m
JOIN krs k ON m.id = k.mahasiswa_id
JOIN matkul mk ON k.matkul_id = mk.id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;