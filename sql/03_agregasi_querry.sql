USE sanamedical_db;

-- FUNGSI AGREGASI DASAR
-- Total jumlah kunjungan yang tercatat
SELECT COUNT(*) AS total_kunjungan
FROM kunjungan;

SELECT COUNT(*) AS total_rekam_medis
FROM rekam_medis;

-- Rata-rata tarif jasa medis seluruh dokter
SELECT AVG(tarif_jasa_medis) AS rata_rata_tarif
FROM dokter;

-- Tarif termurah dan termahal
SELECT MIN(tarif_jasa_medis) AS tarif_termurah,
       MAX(tarif_jasa_medis) AS tarif_termahal
FROM dokter;


-- MENGGUNAKAN KLAUSA ORDER BY
SELECT MIN(tarif_jasa_medis) AS tarif_termurah,
       MAX(tarif_jasa_medis) AS tarif_termahal
FROM dokter
GROUP BY nama_dokter;


-- Jumlah kunjungan per dokter
SELECT id_dokter, COUNT(*) AS jumlah_kunjungan
FROM kunjungan
GROUP BY id_dokter;

--JUMLA KUNJUNGAN DOKTER YANG MENGGUNAKAN JOIN
SELECT k.id_dokter, d.nama_dokter, COUNT(*) AS jumlah_kunjungan
FROM kunjungan k
LEFT JOIN dokter d ON k.id_dokter = d.id_dokter
GROUP BY id_dokter, nama_dokter;



-- 2. Rekap total tagihan pelayanan medis yang sudah selesai diolah
SELECT 
    COUNT(id_rekam_medis) AS total_pemeriksaan,
    SUM(biaya_jasa_dokter) AS total_jasa_dokter,
    SUM(biaya_obat) AS total_biaya_obat,
    SUM(total_tagihan) AS grand_total_pendapatan
FROM rekam_medis;

-- 3. Filter dokter yang memiliki total tagihan lebih dari 150.000 (Contoh klausal HAVING)
SELECT 
    d.nama_dokter,
    COUNT(rm.id_rekam_medis) AS jumlah_pemeriksaan,
    SUM(rm.total_tagihan) AS total_tagihan
FROM dokter d
JOIN kunjungan k ON d.id_dokter = k.id_dokter
JOIN rekam_medis rm ON k.id_kunjungan = rm.id_kunjungan
GROUP BY d.id_dokter, d.nama_dokter
HAVING SUM(rm.total_tagihan) > 150000;

-- 4. Jumlah kunjungan per status, urut dari terbanyak
SELECT status_kunjungan, COUNT(*) AS jumlah
FROM kunjungan
GROUP BY status_kunjungan
ORDER BY jumlah DESC;

-- 5. Total tagihan per periode (bulan)
SELECT DATE_FORMAT(k.tanggal_kunjungan, '%Y-%m') AS periode,
       SUM(r.total_tagihan) AS total_tagihan
FROM rekam_medis r
JOIN kunjungan k ON r.id_kunjungan = k.id_kunjungan
GROUP BY periode
ORDER BY periode;

-- Rekap jumlah kunjungan per dokter
SELECT 
    d.nama_dokter,
    d.spesialisasi,
    COUNT(k.id_kunjungan) AS total_kunjungan
FROM dokter d
LEFT JOIN kunjungan k ON d.id_dokter = k.id_dokter
GROUP BY d.id_dokter, d.nama_dokter, d.spesialisasi;

-- 6. WHERE + HAVING: dokter dengan minimal 2 kunjungan berstatus Selesai
SELECT d.nama_dokter, COUNT(*) AS kunjungan_selesai
FROM kunjungan k
JOIN dokter d ON k.id_dokter = d.id_dokter
WHERE k.status_kunjungan = 'Selesai'
GROUP BY d.nama_dokter
HAVING COUNT(*) >= 2
ORDER BY kunjungan_selesai DESC;

-- UNION DAN UNION ALL
SELECT p.nama_pasien
FROM kunjungan k JOIN pasien p ON k.id_pasien = p.id_pasien
WHERE k.status_kunjungan = 'Selesai'
UNION 
SELECT p.nama_pasien
FROM kunjungan k JOIN pasien p ON k.id_pasien = p.id_pasien
WHERE k.status_kunjungan IN ('Daftar', 'Pemeriksaan');

SELECT p.nama_pasien 
FROM kunjungan k JOIN pasien p ON k.id_pasien = p.id_pasien
WHERE k.status_kunjungan = 'Selesai'
UNION ALL
SELECT p.nama_pasien
FROM kunjungan k JOIN pasien p ON k.id_pasien = p.id_pasien
WHERE k.status_kunjungan IN ('Daftar', 'Pemeriksaan');

-- UNION antar tabel yang berbeda
SELECT nama_pasien AS nama, 'Pasien' AS peran FROM pasien
UNION
SELECT nama_dokter, 'Dokter' FROM dokter
ORDER BY peran, nama;

-- Pelanggaran syarat
SELECT nama_pasien, no_rekam_medis FROM pasien
UNION
SELECT nama_dokter FROM dokter;

-- Pelanggaran syarat berbedas jumlah kolom
SELECT nama_pasien, no_rekam_medis FROM pasien
UNION
SELECT nama_dokter FROM dokter;

-- Untuk revisi
SELECT 
    d.nama_dokter,
    d.spesialisasi,
    COUNT(k.id_kunjungan) AS total_kunjungan
FROM dokter d
LEFT JOIN kunjungan k ON d.id_dokter = k.id_dokter
GROUP BY d.spesialisasi;

-- PELANGGARAN: kolom nama_dokter muncul di SELECT tapi TIDAK ada di GROUP BY
SELECT d.id_dokter, d.nama_dokter, COUNT(k.id_kunjungan) AS jumlah_kunjungan
FROM dokter d
JOIN kunjungan k ON d.id_dokter = k.id_dokter
GROUP BY d.id_dokter;

-- Urutkan dokter berdasarkan spesialisasi (A-Z), lalu di dalam spesialisasi 
-- yang sama, urutkan dari tarif termahal ke termurah
SELECT nama_dokter, spesialisasi, tarif_jasa_medis
FROM dokter
ORDER BY spesialisasi ASC, tarif_jasa_medis DESC;

SHOW CREATE TABLE kunjungan;
INSERT INTO kunjungan (id_pasien, id_dokter, keluhan_utama, status_kunjungan)
VALUES (999, 1, 'tes pelanggaran FK', 'Daftar');
SELECT DATABASE();

SELECT @@sql_mode;