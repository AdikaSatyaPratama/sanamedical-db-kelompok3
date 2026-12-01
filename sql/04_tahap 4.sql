-- Tambah CHECK di tabel dokter: tarif tidak boleh negatif
ALTER TABLE dokter
ADD CONSTRAINT chk_tarif CHECK (tarif_jasa_medis >= 0);

-- Tambah CHECK di tabel rekam_medis: kedua komponen biaya tidak boleh negatif
ALTER TABLE rekam_medis
ADD CONSTRAINT chk_biaya CHECK (biaya_jasa_dokter >= 0 AND biaya_obat >= 0);

SHOW CREATE TABLE pasien;
SHOW CREATE TABLE dokter;
SHOW CREATE TABLE kunjungan;
SHOW CREATE TABLE rekam_medis;


USE sanamedical_db;

-- kueri untuk uji constraint
DELETE FROM pasien WHERE id_pasien = 1;
DELETE FROM dokter WHERE id_dokter = 1;
INSERT INTO kunjungan (id_pasien, id_dokter, keluhan_utama) VALUES 
(99, 1, 'tes');


-- Uji constraint check dokter
INSERT INTO dokter (nama_dokter, spesialisasi, no_izin_praktik, tarif_jasa_medis)
VALUES ('dr. Tes Gagal', 'Dokter Umum', 'SIP/999/2024', -50000);

-- Pelanggaran CHECK di rekam_medis
INSERT INTO rekam_medis (id_kunjungan, diagnosa, terapi_obat, biaya_jasa_dokter, biaya_obat)
VALUES (8, 'Tes', 'Tes', -10000, 5000);

--TEST DELETE PASIEN YANG TIDAK MEMILIKI KUNJUNGAN
INSERT INTO pasien (no_rekam_medis, nama_pasien, tanggal_lahir, jenis_kelamin, alamat, no_telepon)
VALUES ('RM-2026-099', 'Pasien Uji Coba', '2000-01-01', 'L', 'Jl. Percobaan', '080000000');
DELETE FROM pasien WHERE no_rekam_medis = 'RM-2026-099'; 

CREATE OR REPLACE VIEW V_AntreanKlinikHariIni AS
SELECT
    k.id_kunjungan,
    p.no_rekam_medis,
    p.nama_pasien,
    d.nama_dokter,
    d.spesialisasi,
    k.tanggal_kunjungan,
    k.keluhan_utama,
    k.status_kunjungan
FROM kunjungan k
JOIN pasien p ON k.id_pasien = p.id_pasien
JOIN dokter d ON k.id_dokter = d.id_dokter
WHERE DATE(k.tanggal_kunjungan) = CURDATE()
  AND k.status_kunjungan IN ('Daftar', 'Pemeriksaan', 'Selesai', 'Batal')
ORDER BY k.tanggal_kunjungan ASC;

SELECT k.id_kunjungan, p.nama_pasien, d.nama_dokter, k.status_kunjungan
FROM kunjungan k
INNER JOIN pasien p ON k.id_pasien = p.id_pasien
INNER JOIN dokter d ON k.id_dokter = d.id_dokter
ORDER BY id_kunjungan ASC;


SELECT k.id_kunjungan, p.nama_pasien, k.status_kunjungan
FROM kunjungan k
INNER JOIN pasien p USING (id_pasien);

SELECT k.id_kunjungan, k.status_kunjungan, rm.diagnosa
FROM kunjungan k
LEFT JOIN rekam_medis rm ON k.id_kunjungan = rm.id_kunjungan;

SELECT k.id_kunjungan, k.status_kunjungan, rm.diagnosa
FROM kunjungan k
RIGHT JOIN rekam_medis rm ON k.id_kunjungan = rm.id_kunjungan;

SELECT * FROM V_AntreanKlinikHariIni;

INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan) VALUES
(3, 2, NOW(), 'sakit mata', 'Daftar');

SELECT * FROM kunjungan;

SELECT * FROM pasien

SELECT * FROM rekam_medis;

SELECT * FROM pasien
WHERE id_pasien IN (1,3);

UPDATE kunjungan SET status_kunjungan = 'Pemeriksaan' WHERE id_kunjungan = 14;

DESCRIBE kunjungan;

-- REVISI 

-- UJI PELANGGARAN UNIQUE
INSERT INTO pasien (no_rekam_medis, nama_pasien, tanggal_lahir, jenis_kelamin, alamat, no_telepon) VALUES
('RM-2026-005', 'Pria Hebat', NULL, 'P', 'Jl. Harapan Anda No. 12, Singaraja', '08123657480');

SELECT * FROM dokter
NATURAL JOIN kunjungan;
SELECT * FROM dokter
NATURAL JOIN rekam_medis;

SELECT * FROM pasien;
 UPDATE pasien SET id_pasien = 1 WHERE id_pasien = 4

SELECT * FROM kunjungan;
