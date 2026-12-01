-- =========================================================
-- TAHAP 6: DDL FINAL — sanamedical_db
-- Kelompok 3 — SanaMedical Clinic
-- =========================================================

CREATE DATABASE IF NOT EXISTS sanamedical_db;
USE sanamedical_db;

-- Urutan DROP: tabel "anak" (punya FK) dihapus dulu, baru tabel "induk"
DROP TABLE IF EXISTS rekam_medis;
DROP TABLE IF EXISTS pasien_telepon;
DROP TABLE IF EXISTS kunjungan;
DROP TABLE IF EXISTS dokter;
DROP TABLE IF EXISTS pasien;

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

SELECT * FROM pasien_telepon;