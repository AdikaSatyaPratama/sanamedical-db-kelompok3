# File: business.py
from unit_of_work import UnitOfWork
from models import Doctor, Patient, Visit, MedicalRecord
from datetime import datetime


class DoctorService:
    def __init__(self, doctor_dal):
        self.doctor_dal = doctor_dal

    def tambah_dokter(self, nama_dokter, spesialisasi, no_izin_praktik, tarif_jasa_medis):
        if not nama_dokter or not nama_dokter.strip():
            raise ValueError("Nama dokter wajib diisi")
        if not spesialisasi or not spesialisasi.strip():
            raise ValueError("Spesialisasi dokter wajib diisi")
        if not no_izin_praktik or not no_izin_praktik.strip():
            raise ValueError("Nomor Izin Praktik (SIP) wajib diisi")
        if tarif_jasa_medis < 0:
            raise ValueError("Tarif jasa medis tidak boleh bernilai negatif")

        # Cerminan UNIQUE KEY no_izin_praktik di database
        if self.doctor_dal.get_by_sip(no_izin_praktik.strip()) is not None:
            raise ValueError(f"Nomor SIP '{no_izin_praktik}' sudah terdaftar pada dokter lain")

        dokter_baru = Doctor(
            id_dokter=None,
            nama_dokter=nama_dokter.strip(),
            spesialisasi=spesialisasi.strip(),
            no_izin_praktik=no_izin_praktik.strip(),
            tarif_jasa_medis=tarif_jasa_medis
        )
        self.doctor_dal.tambah(dokter_baru)
        return dokter_baru

    def ubah_dokter(self, id_dokter, nama_dokter, spesialisasi, no_izin_praktik, tarif_jasa_medis):
        dokter_lama = self.doctor_dal.get_by_id(id_dokter)
        if dokter_lama is None:
            raise ValueError(f"Dokter dengan ID {id_dokter} tidak ditemukan")
        if not nama_dokter or not nama_dokter.strip():
            raise ValueError("Nama dokter wajib diisi")
        if tarif_jasa_medis < 0:
            raise ValueError("Tarif jasa medis tidak boleh bernilai negatif")

        cek_sip = self.doctor_dal.get_by_sip(no_izin_praktik.strip())
        if cek_sip is not None and cek_sip.id_dokter != id_dokter:
            raise ValueError(f"Nomor SIP '{no_izin_praktik}' sudah digunakan dokter lain")

        dokter_update = Doctor(
            id_dokter=id_dokter,
            nama_dokter=nama_dokter.strip(),
            spesialisasi=spesialisasi.strip(),
            no_izin_praktik=no_izin_praktik.strip(),
            tarif_jasa_medis=tarif_jasa_medis
        )
        self.doctor_dal.ubah(dokter_update)
        return dokter_update

    def hapus_dokter(self, id_dokter):
        if self.doctor_dal.get_by_id(id_dokter) is None:
            raise ValueError(f"Dokter dengan ID {id_dokter} tidak ditemukan")
        self.doctor_dal.hapus(id_dokter)


class PatientService:
    def __init__(self, patient_dal):
        self.patient_dal = patient_dal

    def _validasi_daftar_telepon(self, daftar_telepon):
        bersih = [t.strip() for t in daftar_telepon if t.strip()]
        # Cerminan Composite Primary Key (id_pasien, no_telepon) di tabel pasien_telepon
        if len(bersih) != len(set(bersih)):
            raise ValueError("Terdapat nomor telepon ganda pada pasien yang sama (melanggar Composite Primary Key)")
        return bersih

    def tambah_pasien(self, no_rekam_medis, nama_pasien, tanggal_lahir, jenis_kelamin, alamat, daftar_telepon):
        if not no_rekam_medis or not no_rekam_medis.strip():
            raise ValueError("Nomor Rekam Medis wajib diisi")
        if not nama_pasien or not nama_pasien.strip():
            raise ValueError("Nama pasien wajib diisi")
        if not tanggal_lahir:
            raise ValueError("Tanggal lahir wajib diisi")
        if jenis_kelamin not in ("L", "P"):
            raise ValueError("Jenis kelamin harus 'L' atau 'P'")

        # Cerminan UNIQUE KEY no_rekam_medis
        if self.patient_dal.get_by_no_rm(no_rekam_medis.strip()) is not None:
            raise ValueError(f"No. Rekam Medis '{no_rekam_medis}' sudah terdaftar")

        telepon_valid = self._validasi_daftar_telepon(daftar_telepon)

        pasien_baru = Patient(
            id_pasien=None,
            no_rekam_medis=no_rekam_medis.strip(),
            nama_pasien=nama_pasien.strip(),
            tanggal_lahir=tanggal_lahir,
            jenis_kelamin=jenis_kelamin,
            alamat=alamat.strip() if alamat else "",
            no_telepon=telepon_valid
        )
        self.patient_dal.tambah(pasien_baru)
        return pasien_baru

    def ubah_pasien(self, id_pasien, no_rekam_medis, nama_pasien, tanggal_lahir, jenis_kelamin, alamat, daftar_telepon):
        if self.patient_dal.get_by_id(id_pasien) is None:
            raise ValueError(f"Pasien dengan ID {id_pasien} tidak ditemukan")
        if not nama_pasien or not nama_pasien.strip():
            raise ValueError("Nama pasien wajib diisi")
        if jenis_kelamin not in ("L", "P"):
            raise ValueError("Jenis kelamin harus 'L' atau 'P'")

        cek_rm = self.patient_dal.get_by_no_rm(no_rekam_medis.strip())
        if cek_rm is not None and cek_rm.id_pasien != id_pasien:
            raise ValueError(f"No. Rekam Medis '{no_rekam_medis}' sudah dipakai pasien lain")

        telepon_valid = self._validasi_daftar_telepon(daftar_telepon)

        pasien_update = Patient(
            id_pasien=id_pasien,
            no_rekam_medis=no_rekam_medis.strip(),
            nama_pasien=nama_pasien.strip(),
            tanggal_lahir=tanggal_lahir,
            jenis_kelamin=jenis_kelamin,
            alamat=alamat.strip() if alamat else "",
            no_telepon=telepon_valid
        )
        self.patient_dal.ubah(pasien_update)
        return pasien_update

    def hapus_pasien(self, id_pasien):
        if self.patient_dal.get_by_id(id_pasien) is None:
            raise ValueError(f"Pasien dengan ID {id_pasien} tidak ditemukan")
        self.patient_dal.hapus(id_pasien)


class VisitService:
    def __init__(self, patient_dal, doctor_dal, visit_dal, record_dal=None):
        self.patient_dal = patient_dal
        self.doctor_dal = doctor_dal
        self.visit_dal = visit_dal
        self.record_dal = record_dal

    def registrasi_kunjungan(self, id_pasien, id_dokter, keluhan_utama):
        pasien = self.patient_dal.get_by_id(id_pasien)
        if pasien is None:
            raise ValueError(f"Pasien dengan id {id_pasien} tidak ditemukan")

        dokter = self.doctor_dal.get_by_id(id_dokter)
        if dokter is None:
            raise ValueError(f"Dokter dengan id {id_dokter} tidak ditemukan")

        if not keluhan_utama or keluhan_utama.strip() == "":
            raise ValueError("Keluhan utama wajib diisi saat pendaftaran")

        kunjungan_baru = Visit(
            id_kunjungan=None,
            id_pasien=id_pasien,
            id_dokter=id_dokter,
            tanggal_kunjungan=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            keluhan_utama=keluhan_utama.strip(),
            status_kunjungan='Daftar'
        )
        self.visit_dal.tambah(kunjungan_baru)
        return kunjungan_baru

    def ubah_status_kunjungan(self, id_kunjungan, status_baru):
        if status_baru not in ("Daftar", "Pemeriksaan", "Selesai", "Batal"):
            raise ValueError("Status tidak valid")

        kunjungan = self.visit_dal.get_by_id(id_kunjungan)
        if kunjungan is None:
            raise ValueError(f"Kunjungan dengan id {id_kunjungan} tidak ditemukan")

        if self.record_dal is not None and self.record_dal.get_by_kunjungan(id_kunjungan) is not None:
            raise ValueError(f"Status kunjungan #{id_kunjungan} tidak dapat diubah karena sudah memiliki rekam medis.")

        self.visit_dal.ubah_status(id_kunjungan, status_baru)


class MedicalRecordService:
    def __init__(self, record_dal, visit_dal):
        self.record_dal = record_dal
        self.visit_dal = visit_dal

    def simpan_rekam_medis(self, id_kunjungan, diagnosa, terapi_obat, biaya_jasa_dokter, biaya_obat):
        kunjungan = self.visit_dal.get_by_id(id_kunjungan)
        if kunjungan is None:
            raise ValueError(f"Kunjungan dengan id {id_kunjungan} tidak ditemukan")

        if kunjungan.status_kunjungan == 'Batal':
            raise ValueError("Tidak dapat menyimpan rekam medis untuk kunjungan yang sudah dibatalkan")

        rekam_lama = self.record_dal.get_by_kunjungan(id_kunjungan)
        if rekam_lama is not None:
            raise ValueError(f"Kunjungan {id_kunjungan} sudah memiliki rekam medis sebelumnya")

        if biaya_jasa_dokter < 0 or biaya_obat < 0:
            raise ValueError("Biaya tidak boleh bernilai negatif")

        rekam_baru = MedicalRecord(
            id_rekam_medis=None,
            id_kunjungan=id_kunjungan,
            diagnosa=diagnosa,
            terapi_obat=terapi_obat,
            biaya_jasa_dokter=biaya_jasa_dokter,
            biaya_obat=biaya_obat
        )

        with UnitOfWork() as uow:
            self.record_dal.tambah(rekam_baru, session=uow.session)
            self._update_status_otomatis(id_kunjungan, session=uow.session)
            uow.commit()

        return rekam_baru

    def _update_status_otomatis(self, id_kunjungan, session=None):
        self.visit_dal.ubah_status(id_kunjungan, 'Selesai', session=session)