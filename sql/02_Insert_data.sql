-- Insert Data Pasien
INSERT INTO pasien (no_rekam_medis, nama_pasien, tanggal_lahir, jenis_kelamin, alamat, no_telepon) VALUES
('RM-2026-001', 'Estes Solo Lord', '2005-09-12', 'L', 'Jl. Udayana No. 12, Singaraja', '081234567890'),
('RM-2026-002', 'Made Dewi', '1998-11-20', 'P', 'Jl. Ahmad Yani No. 45, Singaraja', '089876543210'),
('RM-2026-003', 'Kadek Wira', '2000-03-15', 'L', 'Jl. Gajah Mada No. 8, Singaraja', '081322334455');

-- UNTUK TAHAP 4
INSERT INTO pasien (no_rekam_medis, nama_pasien, tanggal_lahir, jenis_kelamin, alamat, no_telepon) VALUES
('RM-2026-003', 'Made Bagus Genjing', '2007-11-17', 'P', 'Jl. Ahmad Aja No. 2, Denpasar', '089098292001');

-- Insert Data Dokter
INSERT INTO dokter (nama_dokter, spesialisasi, no_izin_praktik, tarif_jasa_medis) VALUES
('dr. Budi Santoso, Sp.PD', 'Penyakit Dalam', 'SIP/001/2024', 150000.00),
('dr. Siti Aminah', 'Dokter Umum', 'SIP/002/2024', 80000.00),
('dr. Anang Jua', 'Dokter Umum', 'SIP/003/2024', 180000.00);

INSERT INTO dokter (nama_dokter, spesialisasi, no_izin_praktik, tarif_jasa_medis) VALUES
('dr. Siti Aminah', 'Dokter Kandungan', 'SIP/004/2024', 200000.00);

-- Insert Data Kunjungan (status awal, hari ini) -> id_kunjungan 1, 2, 3
INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan) VALUES
(1, 1, NOW(), 'Demam tinggi dan pusing sejak 2 hari', 'Daftar'),
(2, 2, NOW(), 'Batuk berdahak dan flu', 'Pemeriksaan'),
(3, 3, NOW(), 'Sakit kepala', 'Daftar');
INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan) VALUES
(3, 4, NOW(), 'mual mual', 'Pemeriksaan');


--UNTUK TAHAP 4
INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan) VALUES
(1, 1, NOW(), 'Sesak Nafas', 'Daftar'),
(2, 1, NOW(), 'Sakit Bagian Dada', 'Pemeriksaan'),
(7, 1, NOW(), 'Sakit bagian ulu hati', 'Pemeriksaan');


-- Kunjungan lama yang sudah selesai -> id_kunjungan 4, 5, 6, 7
INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan) VALUES
(1, 1, '2026-09-20 09:00:00', 'Sakit perut', 'Selesai'),
(2, 2, '2026-09-25 10:30:00', 'Tekanan darah tinggi', 'Selesai'),
(1, 1, '2026-10-01 08:15:00', 'Batuk pilek', 'Selesai'),
(3, 3, '2026-10-02 14:00:00', 'Sakit kepala', 'Batal');
INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan) VALUES
(3, 4, '2026-11-16 13:00:00', 'mual mual', 'Selesai');



-- UNTUK TAHAP 4
INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan) VALUES
(3, 3, NOW(), 'Sakit kepala', 'Selesai'),
(1, 1, NOW(), 'Sesak Nafas', 'Selesai'),
(2, 1, NOW(), 'Sakit Bagian Dada', 'Selesai'),
(7, 1, NOW(), 'Sakit bagian ulu hati', 'Selesai');




-- Rekam medis -> merujuk id_kunjungan 4, 5, 6 (yang berstatus 'Selesai'), id kunjungan 7 tidak ada karena di kunjungan yang id_pasien nya 2, dan id_dokter nya 2 itu status nya batal
INSERT INTO rekam_medis (id_kunjungan, diagnosa, terapi_obat, biaya_jasa_dokter, biaya_obat) VALUES
(4, 'Gastritis', 'Antasida, Omeprazole', 150000, 45000),
(5, 'Hipertensi', 'Amlodipine', 150000, 60000),
(6, 'ISPA ringan', 'Paracetamol, CTM', 80000, 25000);
INSERT INTO rekam_medis (id_kunjungan, diagnosa, terapi_obat, biaya_jasa_dokter, biaya_obat) VALUES
(9, 'Hamil', 'Vitamin C', 200000, 50000);


-- UNTUK TAHAP 4
INSERT INTO rekam_medis (id_kunjungan, diagnosa, terapi_obat, biaya_jasa_dokter, biaya_obat) VALUES
(--, 'Asma', 'ventolin Inhaler', 150000, 120000),
(--, 'Alergi kacang', 'Epinefrin', 150000, 20000),
(--, 'Gerd', 'Antasida', 150000, 25000);



-- Cek daftar kunjungan beserta nama pasien dan nama dokternya
SELECT 
    k.id_kunjungan,
    k.tanggal_kunjungan,
    p.nama_pasien,
    d.nama_dokter,
    k.keluhan_utama,
    k.status_kunjungan
FROM kunjungan k
JOIN pasien p ON k.id_pasien = p.id_pasien
JOIN dokter d ON k.id_dokter = d.id_dokter;

SELECT nama_pasien, no_rekam_medis, jenis_kelamin, tanggal_lahir, no_telepon
FROM pasien;

SELECT nama_dokter, no_izin_praktik, tarif_jasa_medis, spesialisasi
FROM dokter
WHERE spesialisasi= 'Dokter Umum';

SELECT id_kunjungan, tanggal_kunjungan, keluhan_utama, status_kunjungan
FROM kunjungan 
WHERE status_kunjungan IN ('Daftar', 'Pemeriksaan'); 

INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan) VALUES
(1, 4, NOW(), 'Demam tinggi dan pusing sejak 2 hari', 'Daftar');

DELETE FROM pasien WHERE id_pasien = 1;



SELECT nama_dokter, no_izin_praktik,
       tarif_jasa_medis, spesialisasi
FROM dokter
WHERE spesialisasi = 'Dokter Umum';

SELECT nama_pasien, tanggal_lahir, jenis_kelamin FROM pasien
WHERE jenis_kelamin = 'L';

SELECT nama_pasien, tanggal_lahir, jenis_kelamin FROM pasien
WHERE jenis_kelamin = 'P';

SELECT * FROM pasien;
SELECT * FROM kunjungan;
SELECT * FROM dokter;

SELECT * FROM rekam_medis;
