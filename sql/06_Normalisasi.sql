-- =========================================================
-- TAHAP 6: DDL FINAL — sanamedical_db
-- Kelompok 3 — SanaMedical Clinic
-- =========================================================

CREATE DATABASE IF NOT EXISTS sanamedical_db;
USE sanamedical_db; 
SHOW TABLES;

SHOW CREATE TABLE pasien_telepon;

SHOW CREATE TABLE pasien;

CREATE TABLE pasien_telepon (
    id_pasien   INT NOT NULL,
    no_telepon  VARCHAR(20) NOT NULL,
    PRIMARY KEY (id_pasien, no_telepon),
    CONSTRAINT fk_telepon_pasien
        FOREIGN KEY (id_pasien) REFERENCES pasien(id_pasien)
        ON DELETE CASCADE
);

ALTER TABLE pasien DROP COLUMN no_telepon;

INSERT INTO pasien_telepon (id_pasien, no_telepon) VALUES
(1, '081234567890'),
(1, '081298765432'),
(2, '089876543210'),
(3, '081322334455');

INSERT INTO pasien_telepon (id_pasien, no_telepon) VALUES
(3, '081322334455');
SELECT * FROM pasien_telepon;
SELECT * FROM pasien;
--STORE PROCEDURE 

DELIMITER //
CREATE PROCEDURE SP_RegistrasiKunjungan(
    IN p_id_pasien INT,
    IN p_id_dokter INT,
    IN p_keluhan_utama VARCHAR(255)
)
BEGIN
    DECLARE v_cek_pasien INT;
    DECLARE v_cek_dokter INT;

    SELECT COUNT(*) INTO v_cek_pasien FROM pasien WHERE id_pasien = p_id_pasien;
    SELECT COUNT(*) INTO v_cek_dokter FROM dokter WHERE id_dokter = p_id_dokter;

    IF v_cek_pasien = 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Pasien tidak ditemukan';
    ELSEIF v_cek_dokter = 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Dokter tidak ditemukan';
    ELSE
        INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan)
        VALUES (p_id_pasien, p_id_dokter, NOW(), p_keluhan_utama, 'Daftar');
    END IF;
END 

DELIMITER ; 

-- UJI COBA
CALL SP_RegistrasiKunjungan(1, 1, 'Nyeri dada sejak kemarin');
SELECT * FROM kunjungan ORDER BY id_kunjungan DESC;

-- Uji validasi, harus error
CALL SP_RegistrasiKunjungan(999, 1, 'Tes pasien tidak ada');



DELIMITER //
CREATE FUNCTION FN_HitungTotalPendapatanDokter(
    p_id_dokter INT,
    p_tanggal_mulai DATE,
    p_tanggal_selesai DATE
)
RETURNS DECIMAL(10,2)
DETERMINISTIC
READS SQL DATA
BEGIN
    DECLARE v_total DECIMAL(10,2);

    SELECT COALESCE(SUM(rm.biaya_jasa_dokter), 0) INTO v_total
    FROM rekam_medis rm
    JOIN kunjungan k ON rm.id_kunjungan = k.id_kunjungan
    WHERE k.id_dokter = p_id_dokter
      AND DATE(k.tanggal_kunjungan) BETWEEN p_tanggal_mulai AND p_tanggal_selesai
      AND k.status_kunjungan = 'Selesai';

    RETURN v_total;
END 

DELIMITER ;

SELECT FN_HitungTotalPendapatanDokter(1, '2026-09-01', '2026-11-30') AS total_pendapatan;
SELECT * FROM rekam_medis;
SELECT * FROM dokter;
SELECT * FROM kunjungan;



DELIMITER //
CREATE TRIGGER TR_OtomatisasiStatusSelesai
AFTER INSERT ON rekam_medis
FOR EACH ROW
BEGIN
    UPDATE kunjungan
    SET status_kunjungan = 'Selesai'
    WHERE id_kunjungan = NEW.id_kunjungan;
END 

DELIMITER ;

SELECT status_kunjungan FROM kunjungan WHERE id_kunjungan = 3;  -- cek dulu
INSERT INTO rekam_medis (id_kunjungan, diagnosa, terapi_obat, biaya_jasa_dokter, biaya_obat)
VALUES (3, 'ISPA', 'Obat batuk', 80000, 20000);
SELECT * FROM rekam_medis;

SELECT * FROM kunjungan WHERE id_kunjungan = 3;  -- cek lagi, harusnya 'Selesai'

--SIMULASI TABEL_UNIVERSAL_CACAT
SELECT
    p.id_pasien,
    p.no_rekam_medis,
    p.nama_pasien,
    p.tanggal_lahir,
    p.jenis_kelamin,
    p.alamat,
    pt.no_telepon,

    d.id_dokter,
    d.nama_dokter,
    d.spesialisasi,
    d.no_izin_praktik,
    d.tarif_jasa_medis,

    k.id_kunjungan,
    k.tanggal_kunjungan,
    k.keluhan_utama,
    k.status_kunjungan,

    rm.id_rekam_medis,
    rm.diagnosa,
    rm.terapi_obat,
    rm.biaya_jasa_dokter,
    rm.biaya_obat,
    rm.total_tagihan

FROM pasien p
LEFT JOIN pasien_telepon pt
    ON p.id_pasien = pt.id_pasien
LEFT JOIN kunjungan k
    ON p.id_pasien = k.id_pasien
LEFT JOIN dokter d
    ON k.id_dokter = d.id_dokter
LEFT JOIN rekam_medis rm
    ON k.id_kunjungan = rm.id_kunjungan;

--Setelah Normalisasi

INSERT INTO dokter(
    nama_dokter,
    spesialisasi,
    no_izin_praktik,
    tarif_jasa_medis
)
VALUES(
    'Dr. Made',
    'Penyakit Dalam',
    'SIP/004/2024',
    110000
);
SELECT * FROM dokter;
SELECT * FROM kunjungan;

SHOW TABLES;
SELECT 'pasien' AS nama_tabel
UNION
SELECT 'pasien_telepon'
UNION
SELECT 'dokter'
UNION
SELECT 'kunjungan'
UNION
SELECT 'rekam_medis';

--tabel_pelanggaran2NF (id_pasien, id_dokter, nama_pasien, nama_dokter, tanggal_kunjungan, keluhan_utama)
--PK = {id_pasien, id_dokter}