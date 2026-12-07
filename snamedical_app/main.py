# File: main.py
from dal import DoctorDAL, PatientDAL, VisitDAL, MedicalRecordDAL
from business import VisitService, MedicalRecordService

def tampilkan_menu():
    print("\n" + "=" * 45)
    print("   SISTEM INFORMASI KLINIK SANAMEDICAL")
    print("=" * 45)
    print("1. Lihat Daftar Dokter")
    print("2. Lihat Daftar Pasien & No. Telepon")
    print("3. Lihat Daftar Kunjungan")
    print("4. Registrasi Kunjungan Baru (VisitService)")
    print("5. Cek Rekam Medis berdasarkan ID Kunjungan")
    print("6. Simpan Rekam Medis Baru (MedicalRecordService)")
    print("0. Keluar")
    print("=" * 45)

def main():
    # Inisialisasi DAL (Single Source of Truth selama program berjalan)
    doctor_dal = DoctorDAL()
    patient_dal = PatientDAL()
    visit_dal = VisitDAL()
    record_dal = MedicalRecordDAL()

    # Inisialisasi Business Layer (Dependency Injection)
    visit_service = VisitService(patient_dal, doctor_dal, visit_dal)
    record_service = MedicalRecordService(record_dal, visit_dal)

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            print("\n--- Daftar Dokter ---")
            for d in doctor_dal.get_all():
                print(d)

        elif pilihan == "2":
            print("\n--- Daftar Pasien (Solusi Impedance Mismatch) ---")
            for p in patient_dal.get_all():
                print(f"{p} -> Telepon: {p.no_telepon}")

        elif pilihan == "3":
            print("\n--- Daftar Kunjungan ---")
            for v in visit_dal.get_all():
                print(f"{v} | Pasien ID: {v.id_pasien} | Dokter ID: {v.id_dokter} | Keluhan: {v.keluhan_utama}")

        elif pilihan == "4":
            print("\n--- Registrasi Kunjungan Baru ---")
            try:
                id_pasien = int(input("Masukkan ID Pasien: "))
                id_dokter = int(input("Masukkan ID Dokter: "))
                keluhan = input("Masukkan Keluhan Utama: ")

                kunjungan_baru = visit_service.registrasi_kunjungan(id_pasien, id_dokter, keluhan)
                print(f"\n[BERHASIL] Kunjungan terdaftar: {kunjungan_baru}")
            except ValueError as e:
                print(f"\n[DITOLAK] {e}")

        elif pilihan == "5":
            print("\n--- Cek Rekam Medis (Kardinalitas 0,1) ---")
            try:
                id_kunjungan = int(input("Masukkan ID Kunjungan: "))
                rekam = record_dal.get_by_kunjungan(id_kunjungan)
                if rekam:
                    print(f"[DITEMUKAN] {rekam} | Diagnosa: {rekam.diagnosa} | Total Tagihan: Rp{rekam.total_tagihan}")
                else:
                    print("[INFO] None (Kunjungan belum diperiksa / belum memiliki rekam medis)")
            except ValueError:
                print("[ERROR] ID Kunjungan harus berupa angka!")

        elif pilihan == "6":
            print("\n--- Simpan Rekam Medis Baru ---")
            try:
                id_kunjungan = int(input("Masukkan ID Kunjungan: "))
                diagnosa = input("Masukkan Diagnosa: ")
                terapi = input("Masukkan Terapi Obat: ")
                biaya_jasa = float(input("Masukkan Biaya Jasa Dokter: "))
                biaya_obat = float(input("Masukkan Biaya Obat: "))

                rekam_baru = record_service.simpan_rekam_medis(
                    id_kunjungan, diagnosa, terapi, biaya_jasa, biaya_obat
                )
                status_terbaru = visit_dal.get_by_id(id_kunjungan).status_kunjungan
                print(f"\n[BERHASIL] Rekam medis tersimpan: {rekam_baru}")
                print(f"[OTOMATIS] Total Tagihan: Rp{rekam_baru.total_tagihan}")
                print(f"[TRIGGER SIMULASI] Status Kunjungan ID {id_kunjungan} otomatis berubah menjadi: '{status_terbaru}'")
            except ValueError as e:
                print(f"\n[DITOLAK] {e}")

        elif pilihan == "0":
            print("\nProgram selesai. Terima kasih!")
            break

        else:
            print("\n[PERINGATAN] Pilihan tidak valid, silakan pilih angka 0 sampai 6.")

if __name__ == "__main__":
    main()