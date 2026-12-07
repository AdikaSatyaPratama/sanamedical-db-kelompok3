# File: app.py
from flask import Flask, render_template, request, jsonify
from dal import DoctorDAL, PatientDAL, VisitDAL, MedicalRecordDAL
from business import DoctorService, PatientService, VisitService, MedicalRecordService

app = Flask(__name__)

# Inisialisasi DAL
doctor_dal = DoctorDAL()
patient_dal = PatientDAL()
visit_dal = VisitDAL()
record_dal = MedicalRecordDAL()

# Inisialisasi Business Layer
doctor_service = DoctorService(doctor_dal)
patient_service = PatientService(patient_dal)
visit_service = VisitService(patient_dal, doctor_dal, visit_dal)
record_service = MedicalRecordService(record_dal, visit_dal)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/data", methods=["GET"])
def get_all_data():
    doctors = [
        {
            "id_dokter": d.id_dokter,
            "nama_dokter": d.nama_dokter,
            "spesialisasi": d.spesialisasi,
            "no_izin_praktik": d.no_izin_praktik,
            "tarif_jasa_medis": d.tarif_jasa_medis,
        }
        for d in doctor_dal.get_all()
    ]

    patients = [
        {
            "id_pasien": p.id_pasien,
            "no_rekam_medis": p.no_rekam_medis,
            "nama_pasien": p.nama_pasien,
            "tanggal_lahir": p.tanggal_lahir,
            "jenis_kelamin": p.jenis_kelamin,
            "alamat": p.alamat,
            "no_telepon": p.no_telepon,
        }
        for p in patient_dal.get_all()
    ]

    visits = [
        {
            "id_kunjungan": v.id_kunjungan,
            "id_pasien": v.id_pasien,
            "id_dokter": v.id_dokter,
            "tanggal_kunjungan": v.tanggal_kunjungan,
            "keluhan_utama": v.keluhan_utama,
            "status_kunjungan": v.status_kunjungan,
        }
        for v in visit_dal.get_all()
    ]

    records = [
        {
            "id_rekam_medis": r.id_rekam_medis,
            "id_kunjungan": r.id_kunjungan,
            "diagnosa": r.diagnosa,
            "terapi_obat": r.terapi_obat,
            "biaya_jasa_dokter": r.biaya_jasa_dokter,
            "biaya_obat": r.biaya_obat,
            "total_tagihan": r.total_tagihan,
        }
        for r in record_dal.get_all()
    ]

    return jsonify({
        "doctors": doctors,
        "patients": patients,
        "visits": visits,
        "records": records
    })


# ================= CRUD PASIEN =================
@app.route("/api/pasien", methods=["POST"])
def tambah_pasien():
    data = request.get_json()
    try:
        telepon_raw = data.get("no_telepon", "")
        daftar_telp = telepon_raw.split(",") if isinstance(telepon_raw, str) else telepon_raw
        pasien = patient_service.tambah_pasien(
            data.get("no_rekam_medis", ""),
            data.get("nama_pasien", ""),
            data.get("tanggal_lahir", ""),
            data.get("jenis_kelamin", ""),
            data.get("alamat", ""),
            daftar_telp
        )
        return jsonify({"message": f"Pasien '{pasien.nama_pasien}' (ID #{pasien.id_pasien}) berhasil ditambahkan!"}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/pasien/<int:id_pasien>", methods=["PUT"])
def ubah_pasien(id_pasien):
    data = request.get_json()
    try:
        telepon_raw = data.get("no_telepon", "")
        daftar_telp = telepon_raw.split(",") if isinstance(telepon_raw, str) else telepon_raw
        pasien = patient_service.ubah_pasien(
            id_pasien,
            data.get("no_rekam_medis", ""),
            data.get("nama_pasien", ""),
            data.get("tanggal_lahir", ""),
            data.get("jenis_kelamin", ""),
            data.get("alamat", ""),
            daftar_telp
        )
        return jsonify({"message": f"Data Pasien #{pasien.id_pasien} berhasil diperbarui!"})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/pasien/<int:id_pasien>", methods=["DELETE"])
def hapus_pasien(id_pasien):
    try:
        patient_service.hapus_pasien(id_pasien)
        return jsonify({"message": f"Pasien #{id_pasien} berhasil dihapus dari database."})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


# ================= CRUD DOKTER =================
@app.route("/api/dokter", methods=["POST"])
def tambah_dokter():
    data = request.get_json()
    try:
        dokter = doctor_service.tambah_dokter(
            data.get("nama_dokter", ""),
            data.get("spesialisasi", ""),
            data.get("no_izin_praktik", ""),
            float(data.get("tarif_jasa_medis", 0))
        )
        return jsonify({"message": f"Dokter '{dokter.nama_dokter}' (ID #{dokter.id_dokter}) berhasil ditambahkan!"}), 201
    except (ValueError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/dokter/<int:id_dokter>", methods=["PUT"])
def ubah_dokter(id_dokter):
    data = request.get_json()
    try:
        dokter = doctor_service.ubah_dokter(
            id_dokter,
            data.get("nama_dokter", ""),
            data.get("spesialisasi", ""),
            data.get("no_izin_praktik", ""),
            float(data.get("tarif_jasa_medis", 0))
        )
        return jsonify({"message": f"Data Dokter #{dokter.id_dokter} berhasil diperbarui!"})
    except (ValueError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/dokter/<int:id_dokter>", methods=["DELETE"])
def hapus_dokter(id_dokter):
    try:
        doctor_service.hapus_dokter(id_dokter)
        return jsonify({"message": f"Dokter #{id_dokter} berhasil dihapus dari database."})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


# ================= KUNJUNGAN =================
@app.route("/api/kunjungan", methods=["POST"])
def tambah_kunjungan():
    data = request.get_json()
    try:
        id_pasien = int(data.get("id_pasien"))
        id_dokter = int(data.get("id_dokter"))
        keluhan = data.get("keluhan_utama", "")

        kunjungan_baru = visit_service.registrasi_kunjungan(id_pasien, id_dokter, keluhan)
        return jsonify({
            "message": f"Kunjungan #{kunjungan_baru.id_kunjungan} berhasil didaftarkan ke MySQL!",
            "id_kunjungan": kunjungan_baru.id_kunjungan
        }), 201
    except (ValueError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/kunjungan/<int:id_kunjungan>/status", methods=["PATCH"])
def ubah_status_kunjungan(id_kunjungan):
    data = request.get_json()
    status_baru = data.get("status_kunjungan")
    if status_baru not in ["Daftar", "Pemeriksaan", "Selesai", "Batal"]:
        return jsonify({"error": "Status tidak valid"}), 400

    visit_dal.ubah_status(id_kunjungan, status_baru)
    return jsonify({"message": f"Status kunjungan #{id_kunjungan} diubah menjadi '{status_baru}'"})


@app.route("/api/kunjungan/<int:id_kunjungan>", methods=["DELETE"])
def hapus_kunjungan(id_kunjungan):
    try:
        visit_dal.hapus(id_kunjungan)
        return jsonify({"message": f"Kunjungan #{id_kunjungan} berhasil dihapus."})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


# ================= REKAM MEDIS =================
@app.route("/api/rekam-medis", methods=["POST"])
def simpan_rekam_medis():
    data = request.get_json()
    try:
        id_kunjungan = int(data.get("id_kunjungan"))
        diagnosa = data.get("diagnosa", "").strip()
        terapi_obat = data.get("terapi_obat", "").strip()
        biaya_jasa = float(data.get("biaya_jasa_dokter", 0))
        biaya_obat = float(data.get("biaya_obat", 0))

        if not diagnosa:
            raise ValueError("Diagnosa wajib diisi!")

        rekam_baru = record_service.simpan_rekam_medis(
            id_kunjungan, diagnosa, terapi_obat, biaya_jasa, biaya_obat
        )
        return jsonify({
            "message": f"Rekam Medis #{rekam_baru.id_rekam_medis} tersimpan! Total Tagihan: Rp{rekam_baru.total_tagihan:,.0f} & Status Kunjungan otomatis berubah menjadi 'Selesai'."
        }), 201
    except (ValueError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/rekam-medis/<int:id_rekam_medis>", methods=["DELETE"])
def hapus_rekam_medis(id_rekam_medis):
    record_dal.hapus(id_rekam_medis)
    return jsonify({"message": f"Rekam Medis #{id_rekam_medis} berhasil dihapus."})


@app.route("/api/rekam-medis/kunjungan/<int:id_kunjungan>", methods=["GET"])
def cek_rekam_medis_kunjungan(id_kunjungan):
    rekam = record_dal.get_by_kunjungan(id_kunjungan)
    if rekam is None:
        return jsonify({"found": False, "data": None})
    return jsonify({
        "found": True,
        "data": {
            "id_rekam_medis": rekam.id_rekam_medis,
            "diagnosa": rekam.diagnosa,
            "terapi_obat": rekam.terapi_obat,
            "total_tagihan": rekam.total_tagihan
        }
    })


if __name__ == "__main__":
    app.run(debug=True)