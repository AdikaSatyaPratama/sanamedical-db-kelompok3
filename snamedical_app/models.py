# File: models.py
# Kelas objek murni, TIDAK ADA kode SQL atau koneksi database di sini

class Patient:
    def __init__(self, id_pasien, no_rekam_medis, nama_pasien, tanggal_lahir, jenis_kelamin, alamat, no_telepon=None):
        self.id_pasien = id_pasien
        self.no_rekam_medis = no_rekam_medis
        self.nama_pasien = nama_pasien
        self.tanggal_lahir = tanggal_lahir
        self.jenis_kelamin = jenis_kelamin
        self.alamat = alamat
        self.no_telepon = no_telepon or []  

    def __repr__(self):
        return f"<Patient(id={self.id_pasien}, nama='{self.nama_pasien}')>"


class Doctor:
    def __init__(self, id_dokter, nama_dokter, spesialisasi, no_izin_praktik, tarif_jasa_medis):
        self.id_dokter = id_dokter
        self.nama_dokter = nama_dokter
        self.spesialisasi = spesialisasi
        self.no_izin_praktik = no_izin_praktik
        self.tarif_jasa_medis = tarif_jasa_medis

    def __repr__(self):
        return f"<Doctor(id={self.id_dokter}, nama='{self.nama_dokter}')>"


class Visit:
    def __init__(self, id_kunjungan, id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan):
        self.id_kunjungan = id_kunjungan
        self.id_pasien = id_pasien
        self.id_dokter = id_dokter
        self.tanggal_kunjungan = tanggal_kunjungan
        self.keluhan_utama = keluhan_utama
        self.status_kunjungan = status_kunjungan

    def __repr__(self):
        return f"<Visit(id={self.id_kunjungan}, status='{self.status_kunjungan}')>"


class MedicalRecord:
    def __init__(self, id_rekam_medis, id_kunjungan, diagnosa, terapi_obat, biaya_jasa_dokter, biaya_obat):
        self.id_rekam_medis = id_rekam_medis
        self.id_kunjungan = id_kunjungan
        self.diagnosa = diagnosa
        self.terapi_obat = terapi_obat
        self.biaya_jasa_dokter = biaya_jasa_dokter
        self.biaya_obat = biaya_obat

    @property
    def total_tagihan(self):
        # Dihitung otomatis di sisi aplikasi, mencerminkan GENERATED COLUMN di database
        return self.biaya_jasa_dokter + self.biaya_obat

    def __repr__(self):
        return f"<MedicalRecord(id={self.id_rekam_medis}, total={self.total_tagihan})>"