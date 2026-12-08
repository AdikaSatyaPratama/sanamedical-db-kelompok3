# File: test_uow.py
from unit_of_work import UnitOfWork  # Sesuaikan jika class UnitOfWork ada di database.py
from dal import VisitDAL, MedicalRecordDAL
from models import MedicalRecord

visit_dal = VisitDAL()
record_dal = MedicalRecordDAL()

# Pilih ID kunjungan yang statusnya masih 'Daftar' dan belum punya rekam medis
ID_KUNJUNGAN_UJI = 1

print("=== SEBELUM UJI ROLLBACK ===")
kunjungan_awal = visit_dal.get_by_id(ID_KUNJUNGAN_UJI)
rekam_awal = record_dal.get_by_kunjungan(ID_KUNJUNGAN_UJI)
print(f"Status Kunjungan #{ID_KUNJUNGAN_UJI}: {kunjungan_awal.status_kunjungan}")
print(f"Data Rekam Medis: {rekam_awal}")

print("\n=== MENJALANKAN TRANSAKSI DENGAN SIMULASI ERROR DI TENGAH JALAN ===")
try:
    with UnitOfWork() as uow:
        # Langkah 1: Simpan rekam medis ke sesi transaksi (flush ke MySQL sementara)
        rekam_uji = MedicalRecord(
            id_rekam_medis=None,
            id_kunjungan=ID_KUNJUNGAN_UJI,
            diagnosa="Tes Rollback UoW",
            terapi_obat="Tidak Ada",
            biaya_jasa_dokter=50000,
            biaya_obat=10000
        )
        record_dal.tambah(rekam_uji, session=uow.session)
        print(f"[INFO] Rekam medis sementara dibuat di sesi dengan ID: {rekam_uji.id_rekam_medis}")

        # Langkah 2: Simulasi kegagalan sistem/jaringan sebelum update status & commit!
        raise RuntimeError("SIMULASI ERROR: Koneksi terputus sebelum transaksi selesai!")

        # Baris di bawah ini tidak akan pernah tercapai
        visit_dal.ubah_status(ID_KUNJUNGAN_UJI, "Selesai", session=uow.session)
        uow.commit()
except RuntimeError as e:
    print(f"[TERTANGKAP] {e}")

print("\n=== SESUDAH UJI ROLLBACK (VERIFIKASI KE MYSQL) ===")
kunjungan_akhir = visit_dal.get_by_id(ID_KUNJUNGAN_UJI)
rekam_akhir = record_dal.get_by_kunjungan(ID_KUNJUNGAN_UJI)
print(f"Status Kunjungan #{ID_KUNJUNGAN_UJI}: {kunjungan_akhir.status_kunjungan}")
print(f"Data Rekam Medis: {rekam_akhir}")