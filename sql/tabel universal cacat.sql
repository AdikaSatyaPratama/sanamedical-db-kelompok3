USE sanamedical_db;

CREATE TABLE tabel_universal_cacat (

    id_pasien INT,
    no_rekam_medis VARCHAR(20),
    nama_pasien VARCHAR(50),
    tanggal_lahir DATE,
    jenis_kelamin ENUM('L','P'),
    alamat TEXT,
    no_telepon VARCHAR(20),

    id_dokter INT,
    nama_dokter VARCHAR(100),
    spesialisasi VARCHAR(50),
    no_izin_praktik VARCHAR(20),
    tarif_jasa_medis DECIMAL(10,2),

    id_kunjungan INT,
    tanggal_kunjungan DATETIME,
    keluhan_utama TEXT,
    status_kunjungan VARCHAR(20),

    id_rekam_medis INT,
    diagnosa TEXT,
    terapi_obat TEXT,
    biaya_jasa_dokter DECIMAL(10,2),
    biaya_obat DECIMAL(10,2),
    total_tagihan DECIMAL(10,2)

);

INSERT INTO tabel_universal_cacat VALUES

(
1,'RM001','Budi Santoso',
'2000-01-10','L',
'Denpasar',
'081234567890',

1,'Dr. Andi Wijaya',
'Umum',
'SIP001',
100000,

1,
'2026-10-01 08:00:00',
'Demam',
'Selesai',

1,
'Influenza',
'Paracetamol',
100000,
50000,
150000
),

(
1,'RM001','Budi Santoso',
'2000-01-10','L',
'Denpasar',
'081234567890',

1,'Dr. Andi Wijaya',
'Umum',
'SIP001',
100000,

2,
'2026-10-15 09:00:00',
'Batuk',
'Selesai',

2,
'ISPA',
'Amoxicillin',
100000,
75000,
175000
),

(
2,'RM002','Siti Aisyah',
'1998-04-12','P',
'Singaraja',
'089876543210',

1,'Dr. Andi Wijaya',
'Umum',
'SIP001',
100000,

3,
'2026-10-20 10:00:00',
'Sakit Kepala',
'Selesai',

3,
'Migrain',
'Paracetamol',
100000,
25000,
125000
),

(
3,'RM003','Made Arya',
'1995-07-20','L',
'Tabanan',
'081322334455',

2,'Dr. Sinta Dewi',
'Penyakit Dalam',
'SIP002',
150000,

4,
'2026-10-22 11:00:00',
'Nyeri Dada',
'Selesai',

4,
'GERD',
'Omeprazole',
150000,
60000,
210000
),

(
4,'RM004','Komang Dewi',
'2001-11-12','P',
'Denpasar',
'081355566677',

2,'Dr. Sinta Dewi',
'Penyakit Dalam',
'SIP002',
150000,

5,
'2026-10-25 13:00:00',
'Mual',
'Selesai',

5,
'Dispepsia',
'Antasida',
150000,
40000,
190000
),

(
5,'RM005','Kadek Putra',
'1997-02-18','L',
'Gianyar',
'081377788899',

3,'Dr. Made Putra',
'Anak',
'SIP003',
200000,

6,
'2026-10-27 14:00:00',
'Demam Tinggi',
'Selesai',

6,
'Infeksi Virus',
'Ibuprofen',
200000,
50000,
250000
),

(
5,'RM005','Kadek Putra',
'1997-02-18','L',
'Gianyar',
'081377788899',

3,'Dr. Made Putra',
'Anak',
'SIP003',
200000,

7,
'2026-11-01 09:00:00',
'Kontrol',
'Selesai',

7,
'Kontrol Pasca Terapi',
'Vitamin',
200000,
30000,
230000
);

SELECT * FROM tabel_universal_cacat;

--Demonstrasi Update Anomaly
SELECT id_dokter,nama_dokter, id_kunjungan
FROM tabel_universal_cacat
WHERE id_dokter = 1;

UPDATE tabel_universal_cacat
SET nama_dokter='Dr. Andi'
WHERE id_kunjungan=1;

--DELETE ANOMALY
SELECT *
FROM tabel_universal_cacat
WHERE id_dokter=3;

DELETE FROM tabel_universal_cacat
WHERE id_kunjungan IN (6,7);

SELECT *
FROM tabel_universal_cacat
WHERE id_dokter=3;