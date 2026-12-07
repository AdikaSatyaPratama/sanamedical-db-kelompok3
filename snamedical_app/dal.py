# File: dal.py (Full CRUD dengan SQLAlchemy ORM)
from sqlalchemy.exc import IntegrityError
from database import SessionLocal
from orm_models import DokterORM, PasienORM, PasienTeleponORM, KunjunganORM, RekamMedisORM
from models import Doctor, Patient, Visit, MedicalRecord


class DoctorDAL:
    def _to_object(self, row: DokterORM) -> Doctor:
        return Doctor(
            id_dokter=row.id_dokter,
            nama_dokter=row.nama_dokter,
            spesialisasi=row.spesialisasi,
            no_izin_praktik=row.no_izin_praktik,
            tarif_jasa_medis=float(row.tarif_jasa_medis)
        )

    def get_by_id(self, id_dokter):
        with SessionLocal() as session:
            row = session.get(DokterORM, id_dokter)
            return self._to_object(row) if row else None

    def get_by_sip(self, no_izin_praktik):
        with SessionLocal() as session:
            row = session.query(DokterORM).filter_by(no_izin_praktik=no_izin_praktik).first()
            return self._to_object(row) if row else None

    def get_all(self):
        with SessionLocal() as session:
            rows = session.query(DokterORM).all()
            return [self._to_object(r) for r in rows]

    def tambah(self, dokter: Doctor):
        with SessionLocal() as session:
            data_baru = DokterORM(
                nama_dokter=dokter.nama_dokter,
                spesialisasi=dokter.spesialisasi,
                no_izin_praktik=dokter.no_izin_praktik,
                tarif_jasa_medis=dokter.tarif_jasa_medis
            )
            session.add(data_baru)
            session.commit()
            session.refresh(data_baru)
            dokter.id_dokter = data_baru.id_dokter

    def ubah(self, dokter: Doctor):
        with SessionLocal() as session:
            row = session.get(DokterORM, dokter.id_dokter)
            if row:
                row.nama_dokter = dokter.nama_dokter
                row.spesialisasi = dokter.spesialisasi
                row.no_izin_praktik = dokter.no_izin_praktik
                row.tarif_jasa_medis = dokter.tarif_jasa_medis
                session.commit()

    def hapus(self, id_dokter):
        with SessionLocal() as session:
            row = session.get(DokterORM, id_dokter)
            if row:
                try:
                    session.delete(row)
                    session.commit()
                except IntegrityError:
                    session.rollback()
                    raise ValueError("Dokter tidak bisa dihapus karena masih memiliki riwayat kunjungan (ON DELETE RESTRICT).")


class PatientDAL:
    def _to_object(self, row: PasienORM) -> Patient:
        daftar_telp = [t.no_telepon for t in row.telepon_list]
        return Patient(
            id_pasien=row.id_pasien,
            no_rekam_medis=row.no_rekam_medis,
            nama_pasien=row.nama_pasien,
            tanggal_lahir=str(row.tanggal_lahir),
            jenis_kelamin=row.jenis_kelamin,
            alamat=row.alamat,
            no_telepon=daftar_telp
        )

    def get_by_id(self, id_pasien):
        with SessionLocal() as session:
            row = session.get(PasienORM, id_pasien)
            return self._to_object(row) if row else None

    def get_by_no_rm(self, no_rekam_medis):
        with SessionLocal() as session:
            row = session.query(PasienORM).filter_by(no_rekam_medis=no_rekam_medis).first()
            return self._to_object(row) if row else None

    def get_all(self):
        with SessionLocal() as session:
            rows = session.query(PasienORM).all()
            return [self._to_object(r) for r in rows]

    def tambah(self, pasien: Patient):
        with SessionLocal() as session:
            # Ubah list no_telepon menjadi objek relasi PasienTeleponORM (Weak Entity)
            relasi_telepon = [PasienTeleponORM(no_telepon=tel) for tel in pasien.no_telepon]
            data_baru = PasienORM(
                no_rekam_medis=pasien.no_rekam_medis,
                nama_pasien=pasien.nama_pasien,
                tanggal_lahir=pasien.tanggal_lahir,
                jenis_kelamin=pasien.jenis_kelamin,
                alamat=pasien.alamat,
                telepon_list=relasi_telepon
            )
            session.add(data_baru)
            session.commit()
            session.refresh(data_baru)
            pasien.id_pasien = data_baru.id_pasien

    def ubah(self, pasien: Patient):
        with SessionLocal() as session:
            row = session.get(PasienORM, pasien.id_pasien)
            if row:
                row.no_rekam_medis = pasien.no_rekam_medis
                row.nama_pasien = pasien.nama_pasien
                row.tanggal_lahir = pasien.tanggal_lahir
                row.jenis_kelamin = pasien.jenis_kelamin
                row.alamat = pasien.alamat
                # Perbarui daftar telepon (delete-orphan otomatis menghapus nomor lama yang dibuang)
                row.telepon_list.clear()
                for tel in pasien.no_telepon:
                    row.telepon_list.append(PasienTeleponORM(no_telepon=tel))
                session.commit()

    def hapus(self, id_pasien):
        with SessionLocal() as session:
            row = session.get(PasienORM, id_pasien)
            if row:
                try:
                    session.delete(row)
                    session.commit()
                except IntegrityError:
                    session.rollback()
                    raise ValueError("Pasien tidak bisa dihapus karena masih memiliki riwayat kunjungan (ON DELETE RESTRICT).")


class VisitDAL:
    def _to_object(self, row: KunjunganORM) -> Visit:
        return Visit(
            id_kunjungan=row.id_kunjungan,
            id_pasien=row.id_pasien,
            id_dokter=row.id_dokter,
            tanggal_kunjungan=str(row.tanggal_kunjungan),
            keluhan_utama=row.keluhan_utama,
            status_kunjungan=row.status_kunjungan
        )

    def get_by_id(self, id_kunjungan):
        with SessionLocal() as session:
            row = session.get(KunjunganORM, id_kunjungan)
            return self._to_object(row) if row else None

    def get_all(self):
        with SessionLocal() as session:
            rows = session.query(KunjunganORM).all()
            return [self._to_object(r) for r in rows]

    def get_by_pasien(self, id_pasien):
        with SessionLocal() as session:
            rows = session.query(KunjunganORM).filter_by(id_pasien=id_pasien).all()
            return [self._to_object(r) for r in rows]

    def tambah(self, kunjungan: Visit):
        with SessionLocal() as session:
            data_baru = KunjunganORM(
                id_pasien=kunjungan.id_pasien,
                id_dokter=kunjungan.id_dokter,
                tanggal_kunjungan=kunjungan.tanggal_kunjungan,
                keluhan_utama=kunjungan.keluhan_utama,
                status_kunjungan=kunjungan.status_kunjungan
            )
            session.add(data_baru)
            session.commit()
            session.refresh(data_baru)
            kunjungan.id_kunjungan = data_baru.id_kunjungan

    def ubah_status(self, id_kunjungan, status_baru):
        with SessionLocal() as session:
            row = session.get(KunjunganORM, id_kunjungan)
            if row:
                row.status_kunjungan = status_baru
                session.commit()

    def hapus(self, id_kunjungan):
        with SessionLocal() as session:
            row = session.get(KunjunganORM, id_kunjungan)
            if row:
                try:
                    session.delete(row)
                    session.commit()
                except IntegrityError:
                    session.rollback()
                    raise ValueError("Kunjungan tidak bisa dihapus karena sudah memiliki rekam medis.")


class MedicalRecordDAL:
    def _to_object(self, row: RekamMedisORM) -> MedicalRecord:
        return MedicalRecord(
            id_rekam_medis=row.id_rekam_medis,
            id_kunjungan=row.id_kunjungan,
            diagnosa=row.diagnosa,
            terapi_obat=row.terapi_obat,
            biaya_jasa_dokter=float(row.biaya_jasa_dokter),
            biaya_obat=float(row.biaya_obat)
        )

    def get_by_id(self, id_rekam_medis):
        with SessionLocal() as session:
            row = session.get(RekamMedisORM, id_rekam_medis)
            return self._to_object(row) if row else None

    def get_by_kunjungan(self, id_kunjungan):
        with SessionLocal() as session:
            row = session.query(RekamMedisORM).filter_by(id_kunjungan=id_kunjungan).first()
            return self._to_object(row) if row else None

    def get_all(self):
        with SessionLocal() as session:
            rows = session.query(RekamMedisORM).all()
            return [self._to_object(r) for r in rows]

    def tambah(self, rekam: MedicalRecord):
        with SessionLocal() as session:
            data_baru = RekamMedisORM(
                id_kunjungan=rekam.id_kunjungan,
                diagnosa=rekam.diagnosa,
                terapi_obat=rekam.terapi_obat,
                biaya_jasa_dokter=rekam.biaya_jasa_dokter,
                biaya_obat=rekam.biaya_obat
            )
            session.add(data_baru)
            session.commit()
            session.refresh(data_baru)
            rekam.id_rekam_medis = data_baru.id_rekam_medis

    def hapus(self, id_rekam_medis):
        with SessionLocal() as session:
            row = session.get(RekamMedisORM, id_rekam_medis)
            if row:
                session.delete(row)
                session.commit()