# File: dal.py
from models import Doctor, Patient, Visit, MedicalRecord

class DoctorDAL:
    def __init__(self):
        # Simulasi data fisik database (tuples hasil query SQL).
        # Pada Tahap 8, ini akan diganti koneksi MySQL via SQLAlchemy.
        self._database_mock = [
            (1, 'dr. Budi Santoso, Sp.PD', 'Penyakit Dalam', 'SIP/001/2024', 150000.00),
            (2, 'dr. Siti Aminah', 'Dokter Umum', 'SIP/002/2024', 80000.00),
            (3, 'dr. Anang Jua', 'Dokter Umum', 'SIP/003/2024', 180000.00),
        ]

    def get_by_id(self, id_dokter):
        """Mencari satu dokter berdasarkan ID, memetakan tuple -> Plain Object"""
        for row in self._database_mock:
            if row[0] == id_dokter:
                return Doctor(id_dokter=row[0], nama_dokter=row[1], spesialisasi=row[2],
                              no_izin_praktik=row[3], tarif_jasa_medis=row[4])
        return None

    def get_all(self):
        """Mengambil semua dokter sebagai list of Plain Objects"""
        return [Doctor(id_dokter=r[0], nama_dokter=r[1], spesialisasi=r[2],
                       no_izin_praktik=r[3], tarif_jasa_medis=r[4]) for r in self._database_mock]

class PatientDAL:
    def __init__(self):
        # Data mentah tabel pasien (tuples hasil query SQL)
        self._database_mock = [
            (1, 'RM-2026-001', 'Estes Solo Lord', '2005-09-12', 'L', 'Jl. Udayana No. 12, Singaraja'),
            (2, 'RM-2026-002', 'Made Dewi', '1998-11-20', 'P', 'Jl. Ahmad Yani No. 45, Singaraja'),
            (3, 'RM-2026-003', 'Kadek Wira', '2000-03-15', 'L', 'Jl. Gajah Mada No. 8, Singaraja'),
        ]
        # Data mentah tabel pasien_telepon (weak entity, satu pasien bisa punya banyak baris)
        self._telepon_mock = [
            (1, '081234567890'),
            (1, '081298765432'),
            (2, '089876543210'),
            (3, '081322334455'),
        ]

    def _ambil_telepon(self, id_pasien):
        """Helper: ambil semua nomor telepon milik satu pasien, jadi list biasa.
           Di sinilah impedance mismatch diatasi: data yang di SQL terpisah jadi tabel,
           di Python cukup jadi satu atribut list di dalam objek Patient."""
        return [row[1] for row in self._telepon_mock if row[0] == id_pasien]

    def get_by_id(self, id_pasien):
        for row in self._database_mock:
            if row[0] == id_pasien:
                return Patient(id_pasien=row[0], no_rekam_medis=row[1], nama_pasien=row[2],
                               tanggal_lahir=row[3], jenis_kelamin=row[4], alamat=row[5],
                               no_telepon=self._ambil_telepon(row[0]))
        return None

    def get_all(self):
        return [Patient(id_pasien=r[0], no_rekam_medis=r[1], nama_pasien=r[2],
                        tanggal_lahir=r[3], jenis_kelamin=r[4], alamat=r[5],
                        no_telepon=self._ambil_telepon(r[0])) for r in self._database_mock]


class VisitDAL:
    def __init__(self):
        # id_kunjungan, id_pasien, id_dokter, tanggal_kunjungan, keluhan_utama, status_kunjungan
        self._database_mock = [
            (1, 1, 1, '2026-10-15 08:00:00', 'Demam tinggi dan pusing sejak 2 hari', 'Daftar'),
            (2, 2, 2, '2026-10-15 08:30:00', 'Batuk berdahak dan flu', 'Pemeriksaan'),
            (3, 2, 3, '2026-10-15 09:00:00', 'Sakit kepala', 'Daftar'),
            (4, 1, 1, '2026-09-20 09:00:00', 'Sakit perut', 'Selesai'),
            (5, 2, 1, '2026-09-25 10:30:00', 'Tekanan darah tinggi', 'Selesai'),
            (6, 1, 2, '2026-10-01 08:15:00', 'Batuk pilek', 'Selesai'),
            (7, 2, 2, '2026-10-02 14:00:00', 'Sakit kepala', 'Batal'),
        ]

    def get_by_id(self, id_kunjungan):
        for row in self._database_mock:
            if row[0] == id_kunjungan:
                return Visit(id_kunjungan=row[0], id_pasien=row[1], id_dokter=row[2],
                            tanggal_kunjungan=row[3], keluhan_utama=row[4], status_kunjungan=row[5])
        return None

    def get_all(self):
        return [Visit(id_kunjungan=r[0], id_pasien=r[1], id_dokter=r[2],
                      tanggal_kunjungan=r[3], keluhan_utama=r[4], status_kunjungan=r[5])
                for r in self._database_mock]

    def get_by_pasien(self, id_pasien):
        """Tambahan: ambil semua kunjungan milik satu pasien tertentu"""
        return [self._to_object(r) for r in self._database_mock if r[1] == id_pasien]

    def _to_object(self, row):
        return Visit(id_kunjungan=row[0], id_pasien=row[1], id_dokter=row[2],
                    tanggal_kunjungan=row[3], keluhan_utama=row[4], status_kunjungan=row[5])

    # Tambahkan method ini di dalam class VisitDAL yang sudah ada
    def tambah(self, kunjungan: Visit):
        """Simulasi INSERT: menambah baris baru ke _database_mock (masih di memori, belum ke MySQL asli)"""
        self._database_mock.append((
            kunjungan.id_kunjungan, kunjungan.id_pasien, kunjungan.id_dokter,
            kunjungan.tanggal_kunjungan, kunjungan.keluhan_utama, kunjungan.status_kunjungan
        ))

        # Tambahkan di dalam class VisitDAL
    def ubah_status(self, id_kunjungan, status_baru):
        """Simulasi UPDATE status_kunjungan, mencerminkan efek Trigger di Tahap 6"""
        for i, row in enumerate(self._database_mock):
            if row[0] == id_kunjungan:
                self._database_mock[i] = (row[0], row[1], row[2], row[3], row[4], status_baru)
                break



class MedicalRecordDAL:
    def __init__(self):
        # id_rekam_medis, id_kunjungan, diagnosa, terapi_obat, biaya_jasa_dokter, biaya_obat
        # (total_tagihan TIDAK disimpan di sini, karena dihitung otomatis lewat @property)
        self._database_mock = [
            (1, 4, 'Gastritis', 'Antasida, Omeprazole', 150000, 45000),
            (2, 5, 'Hipertensi', 'Amlodipine', 150000, 60000),
            (3, 6, 'ISPA ringan', 'Paracetamol, CTM', 80000, 25000),
        ]

    def get_by_id(self, id_rekam_medis):
        for row in self._database_mock:
            if row[0] == id_rekam_medis:
                return MedicalRecord(id_rekam_medis=row[0], id_kunjungan=row[1], diagnosa=row[2],
                                     terapi_obat=row[3], biaya_jasa_dokter=row[4], biaya_obat=row[5])
        return None

    def get_by_kunjungan(self, id_kunjungan):
        """Cari rekam medis berdasarkan id_kunjungan (ingat, relasinya 1:1 dan opsional)"""
        for row in self._database_mock:
            if row[1] == id_kunjungan:
                return MedicalRecord(id_rekam_medis=row[0], id_kunjungan=row[1], diagnosa=row[2],
                                     terapi_obat=row[3], biaya_jasa_dokter=row[4], biaya_obat=row[5])
        return None  # mengembalikan None kalau kunjungan belum punya rekam medis (status belum 'Selesai')

    def get_all(self):
        return [MedicalRecord(id_rekam_medis=r[0], id_kunjungan=r[1], diagnosa=r[2],
                              terapi_obat=r[3], biaya_jasa_dokter=r[4], biaya_obat=r[5])
                for r in self._database_mock]

    def tambah(self, rekam: MedicalRecord):
        """Simulasi INSERT ke _database_mock"""
        self._database_mock.append((
            rekam.id_rekam_medis, rekam.id_kunjungan, rekam.diagnosa,
            rekam.terapi_obat, rekam.biaya_jasa_dokter, rekam.biaya_obat 
    ))

