# File: orm_models.py
from sqlalchemy import Column, Integer, String, Date, DateTime, Enum, Text, DECIMAL, ForeignKey, Computed
from sqlalchemy.orm import relationship
from database import Base

class DokterORM(Base):
    __tablename__ = "dokter"

    id_dokter = Column(Integer, primary_key=True, autoincrement=True)
    nama_dokter = Column(String(100), nullable=False)
    spesialisasi = Column(String(50), nullable=False)
    no_izin_praktik = Column(String(20), nullable=False, unique=True)
    tarif_jasa_medis = Column(DECIMAL(10, 2), nullable=False, default=0.00)


class PasienORM(Base):
    __tablename__ = "pasien"

    id_pasien = Column(Integer, primary_key=True, autoincrement=True)
    no_rekam_medis = Column(String(20), nullable=False, unique=True)
    nama_pasien = Column(String(50), nullable=False)
    tanggal_lahir = Column(Date, nullable=False)
    jenis_kelamin = Column(Enum('L', 'P'), nullable=False)
    alamat = Column(Text)

    # Relasi 1-ke-Banyak ke tabel pasien_telepon (solusi Impedance Mismatch di ORM)
    telepon_list = relationship("PasienTeleponORM", back_populates="pasien", cascade="all, delete-orphan")


class PasienTeleponORM(Base):
    __tablename__ = "pasien_telepon"

    id_pasien = Column(Integer, ForeignKey("pasien.id_pasien", ondelete="CASCADE"), primary_key=True)
    no_telepon = Column(String(20), primary_key=True)

    pasien = relationship("PasienORM", back_populates="telepon_list")


class KunjunganORM(Base):
    __tablename__ = "kunjungan"

    id_kunjungan = Column(Integer, primary_key=True, autoincrement=True)
    id_pasien = Column(Integer, ForeignKey("pasien.id_pasien"), nullable=False)
    id_dokter = Column(Integer, ForeignKey("dokter.id_dokter"), nullable=False)
    tanggal_kunjungan = Column(DateTime, nullable=False)
    keluhan_utama = Column(Text, nullable=False)
    status_kunjungan = Column(Enum('Daftar', 'Pemeriksaan', 'Selesai', 'Batal'), nullable=False, default='Daftar')


class RekamMedisORM(Base):
    __tablename__ = "rekam_medis"

    id_rekam_medis = Column(Integer, primary_key=True, autoincrement=True)
    id_kunjungan = Column(Integer, ForeignKey("kunjungan.id_kunjungan"), nullable=False, unique=True)
    diagnosa = Column(Text, nullable=False)
    terapi_obat = Column(Text)
    biaya_jasa_dokter = Column(DECIMAL(10, 2), nullable=False, default=0.00)
    biaya_obat = Column(DECIMAL(10, 2), nullable=False, default=0.00)
    # Computed memberitahu SQLAlchemy bahwa kolom ini GENERATED ALWAYS di MySQL (jangan di-INSERT manual)
    total_tagihan = Column(DECIMAL(10, 2), Computed("biaya_jasa_dokter + biaya_obat", persisted=True))