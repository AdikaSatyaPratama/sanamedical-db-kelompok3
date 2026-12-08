// File: static/app.js
let appData = { doctors: [], patients: [], visits: [], records: [] };

function formatRupiah(angka) {
  return "Rp " + Number(angka || 0).toLocaleString("id-ID");
}

function showAlert(message, isError = false) {
  const box = document.getElementById("alertBox");
  const text = document.getElementById("alertText");
  box.className = isError
    ? "rounded-xl p-4 border text-sm font-medium flex items-start justify-between gap-4 shadow-sm bg-rose-50 border-rose-200 text-rose-800"
    : "rounded-xl p-4 border text-sm font-medium flex items-start justify-between gap-4 shadow-sm bg-emerald-50 border-emerald-200 text-emerald-800";
  text.textContent = (isError ? "[DITOLAK BUSINESS LAYER / DB] " : "[SUKSES] ") + message;
  box.classList.remove("hidden");
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function hideAlert() {
  document.getElementById("alertBox").classList.add("hidden");
}

function switchTab(tabName) {
  ["dashboard", "pasien", "dokter", "kunjungan", "rekam"].forEach(name => {
    document.getElementById("view-" + name).classList.add("hidden");
    const btn = document.getElementById("tab-" + name);
    btn.className = "tab-btn px-4 py-2 rounded-lg text-sm font-semibold bg-white text-slate-600 hover:bg-slate-100 border border-slate-200";
  });
  document.getElementById("view-" + tabName).classList.remove("hidden");
  document.getElementById("tab-" + tabName).className = "tab-btn px-4 py-2 rounded-lg text-sm font-semibold bg-teal-600 text-white shadow-sm";
}

async function loadData() {
  const res = await fetch("/api/data");
  appData = await res.json();
  renderAll();
}

function renderAll() {
  document.getElementById("stat-dokter").textContent = appData.doctors.length;
  document.getElementById("stat-pasien").textContent = appData.patients.length;
  document.getElementById("stat-kunjungan").textContent = appData.visits.length;
  document.getElementById("stat-rekam").textContent = appData.records.length;

  const selPendapatan = document.getElementById("selectDokterPendapatan");
  const selDokter = document.getElementById("inputIdDokter");
  selPendapatan.innerHTML = appData.doctors.map(d => `<option value="${d.id_dokter}">${d.nama_dokter} (${d.spesialisasi})</option>`).join("");
  selDokter.innerHTML = appData.doctors.map(d => `<option value="${d.id_dokter}">ID ${d.id_dokter} - ${d.nama_dokter}</option>`).join("");
  hitungPendapatanDokter();

  const selPasien = document.getElementById("inputIdPasien");
  selPasien.innerHTML = appData.patients.map(p => `<option value="${p.id_pasien}">ID ${p.id_pasien} - ${p.nama_pasien} (${p.no_rekam_medis})</option>`).join("");

  // Render Tabel Pasien
  document.getElementById("table-pasien").innerHTML = appData.patients.map(p => `
    <tr class="hover:bg-slate-50">
      <td class="py-3 px-2 font-semibold">${p.id_pasien}</td>
      <td class="py-3 px-2 font-mono text-xs">${p.no_rekam_medis}</td>
      <td class="py-3 px-2">
        <div class="font-medium">${p.nama_pasien} (${p.jenis_kelamin})</div>
        <div class="text-xs text-slate-400">${p.tanggal_lahir} · ${p.alamat || "-"}</div>
      </td>
      <td class="py-3 px-2">
        ${p.no_telepon.length
          ? p.no_telepon.map(tel => `<span class="inline-block bg-teal-50 text-teal-700 border border-teal-200 text-xs font-mono px-2 py-0.5 rounded mr-1 mb-1">${tel}</span>`).join("")
          : `<span class="text-xs text-slate-400">[]</span>`}
      </td>
      <td class="py-3 px-2 text-right space-x-1 whitespace-nowrap">
        <button onclick="editPasien(${p.id_pasien})" class="text-xs bg-amber-100 hover:bg-amber-200 text-amber-800 px-2.5 py-1 rounded font-semibold">Edit</button>
        <button onclick="hapusPasien(${p.id_pasien})" class="text-xs bg-rose-100 hover:bg-rose-200 text-rose-800 px-2.5 py-1 rounded font-semibold">Hapus</button>
      </td>
    </tr>
  `).join("");

  // Render Tabel Dokter
  document.getElementById("table-dokter").innerHTML = appData.doctors.map(d => `
    <tr class="hover:bg-slate-50">
      <td class="py-3 px-2 font-semibold">${d.id_dokter}</td>
      <td class="py-3 px-2 font-medium">${d.nama_dokter}</td>
      <td class="py-3 px-2">${d.spesialisasi}</td>
      <td class="py-3 px-2 font-mono text-xs">${d.no_izin_praktik}</td>
      <td class="py-3 px-2 font-semibold text-teal-700">${formatRupiah(d.tarif_jasa_medis)}</td>
      <td class="py-3 px-2 text-right space-x-1 whitespace-nowrap">
        <button onclick="editDokter(${d.id_dokter})" class="text-xs bg-amber-100 hover:bg-amber-200 text-amber-800 px-2.5 py-1 rounded font-semibold">Edit</button>
        <button onclick="hapusDokter(${d.id_dokter})" class="text-xs bg-rose-100 hover:bg-rose-200 text-rose-800 px-2.5 py-1 rounded font-semibold">Hapus</button>
      </td>
    </tr>
  `).join("");

  // Render Tabel Kunjungan
 const badgeColor = {
    "Daftar": "bg-amber-100 text-amber-800",
    "Pemeriksaan": "bg-blue-100 text-blue-800",
    "Selesai": "bg-emerald-100 text-emerald-800",
    "Batal": "bg-rose-100 text-rose-800"
  };
  document.getElementById("table-kunjungan").innerHTML = appData.visits.map(v => {
    const pasien = appData.patients.find(p => p.id_pasien === v.id_pasien);
    const dokter = appData.doctors.find(d => d.id_dokter === v.id_dokter);
    const punyaRekamMedis = appData.records.some(r => r.id_kunjungan === v.id_kunjungan);

    return `
      <tr class="hover:bg-slate-50">
        <td class="py-3 px-2 font-bold">${v.id_kunjungan}</td>
        <td class="py-3 px-2">
          <div class="font-medium text-slate-800">${pasien ? pasien.nama_pasien : "-"}</div>
          <div class="text-xs text-slate-400">ID: ${v.id_pasien}</div>
        </td>
        <td class="py-3 px-2">
          <div class="font-medium text-slate-800">${dokter ? dokter.nama_dokter : "-"}</div>
          <div class="text-xs text-slate-400">ID: ${v.id_dokter}</div>
        </td>
        <td class="py-3 px-2">${v.keluhan_utama}</td>
        <td class="py-3 px-2">
          <span class="px-2.5 py-1 rounded-full text-xs font-semibold ${badgeColor[v.status_kunjungan] || 'bg-slate-100'}">
            ${v.status_kunjungan}
          </span>
        </td>
        <td class="py-3 px-2">
          <select onchange="ubahStatus(${v.id_kunjungan}, this.value)" ${punyaRekamMedis ? "disabled title='Status terkunci karena kunjungan sudah memiliki rekam medis'" : ""} class="border border-slate-300 rounded px-2 py-1 text-xs ${punyaRekamMedis ? "bg-slate-100 text-slate-400 cursor-not-allowed" : "bg-white"}">
            ${["Daftar", "Pemeriksaan", "Selesai", "Batal"].map(st => `<option value="${st}" ${v.status_kunjungan === st ? "selected" : ""}>${st}</option>`).join("")}
          </select>
        </td>
        <td class="py-3 px-2 text-right">
          <button onclick="hapusKunjungan(${v.id_kunjungan})" class="text-xs bg-rose-100 hover:bg-rose-200 text-rose-800 px-2.5 py-1 rounded font-semibold">Hapus</button>
        </td>
      </tr>
    `;
  }).join("");

  // Render Tabel Rekam Medis
  document.getElementById("table-rekam").innerHTML = appData.records.map(r => `
    <tr class="hover:bg-slate-50">
      <td class="py-3 px-2 font-bold">${r.id_rekam_medis}</td>
      <td class="py-3 px-2">Kunjungan #${r.id_kunjungan}</td>
      <td class="py-3 px-2 font-medium">${r.diagnosa}</td>
      <td class="py-3 px-2 text-slate-500">${r.terapi_obat || "-"}</td>
      <td class="py-3 px-2 font-bold text-emerald-700">${formatRupiah(r.total_tagihan)}</td>
      <td class="py-3 px-2 text-right">
        <button onclick="hapusRekamMedis(${r.id_rekam_medis})" class="text-xs bg-rose-100 hover:bg-rose-200 text-rose-800 px-2.5 py-1 rounded font-semibold">Hapus</button>
      </td>
    </tr>
  `).join("");
}

// ================= CRUD PASIEN HANDLERS =================
function editPasien(idPasien) {
  const p = appData.patients.find(item => item.id_pasien === idPasien);
  if (!p) return;
  document.getElementById("pasienEditId").value = p.id_pasien;
  document.getElementById("pasienNoRm").value = p.no_rekam_medis;
  document.getElementById("pasienNama").value = p.nama_pasien;
  document.getElementById("pasienTglLahir").value = p.tanggal_lahir;
  document.getElementById("pasienJk").value = p.jenis_kelamin;
  document.getElementById("pasienAlamat").value = p.alamat || "";
  document.getElementById("pasienTelepon").value = p.no_telepon.join(", ");

  document.getElementById("formPasienTitle").textContent = `Edit Pasien #${p.id_pasien}`;
  document.getElementById("btnSubmitPasien").textContent = "Update Data Pasien";
  document.getElementById("btnBatalEditPasien").classList.remove("hidden");
}

function resetFormPasien() {
  document.getElementById("formPasien").reset();
  document.getElementById("pasienEditId").value = "";
  document.getElementById("formPasienTitle").textContent = "Tambah Pasien Baru";
  document.getElementById("btnSubmitPasien").textContent = "Simpan Pasien";
  document.getElementById("btnBatalEditPasien").classList.add("hidden");
}

async function submitPasien(e) {
  e.preventDefault();
  const editId = document.getElementById("pasienEditId").value;
  const payload = {
    no_rekam_medis: document.getElementById("pasienNoRm").value,
    nama_pasien: document.getElementById("pasienNama").value,
    tanggal_lahir: document.getElementById("pasienTglLahir").value,
    jenis_kelamin: document.getElementById("pasienJk").value,
    alamat: document.getElementById("pasienAlamat").value,
    no_telepon: document.getElementById("pasienTelepon").value
  };

  const url = editId ? `/api/pasien/${editId}` : "/api/pasien";
  const method = editId ? "PUT" : "POST";

  const res = await fetch(url, {
    method: method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  if (!res.ok) {
    showAlert(data.error, true);
  } else {
    showAlert(data.message, false);
    resetFormPasien();
    await loadData();
  }
}

async function hapusPasien(idPasien) {
  if (!confirm(`Yakin ingin menghapus Pasien #${idPasien}?`)) return;
  const res = await fetch(`/api/pasien/${idPasien}`, { method: "DELETE" });
  const data = await res.json();
  if (!res.ok) {
    showAlert(data.error, true);
  } else {
    showAlert(data.message, false);
    await loadData();
  }
}

// ================= CRUD DOKTER HANDLERS =================
function editDokter(idDokter) {
  const d = appData.doctors.find(item => item.id_dokter === idDokter);
  if (!d) return;
  document.getElementById("dokterEditId").value = d.id_dokter;
  document.getElementById("dokterNama").value = d.nama_dokter;
  document.getElementById("dokterSpesialisasi").value = d.spesialisasi;
  document.getElementById("dokterSip").value = d.no_izin_praktik;
  document.getElementById("dokterTarif").value = d.tarif_jasa_medis;

  document.getElementById("formDokterTitle").textContent = `Edit Dokter #${d.id_dokter}`;
  document.getElementById("btnSubmitDokter").textContent = "Update Data Dokter";
  document.getElementById("btnBatalEditDokter").classList.remove("hidden");
}

function resetFormDokter() {
  document.getElementById("formDokter").reset();
  document.getElementById("dokterEditId").value = "";
  document.getElementById("formDokterTitle").textContent = "Tambah Dokter Baru";
  document.getElementById("btnSubmitDokter").textContent = "Simpan Dokter";
  document.getElementById("btnBatalEditDokter").classList.add("hidden");
}

async function submitDokter(e) {
  e.preventDefault();
  const editId = document.getElementById("dokterEditId").value;
  const payload = {
    nama_dokter: document.getElementById("dokterNama").value,
    spesialisasi: document.getElementById("dokterSpesialisasi").value,
    no_izin_praktik: document.getElementById("dokterSip").value,
    tarif_jasa_medis: document.getElementById("dokterTarif").value
  };

  const url = editId ? `/api/dokter/${editId}` : "/api/dokter";
  const method = editId ? "PUT" : "POST";

  const res = await fetch(url, {
    method: method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  if (!res.ok) {
    showAlert(data.error, true);
  } else {
    showAlert(data.message, false);
    resetFormDokter();
    await loadData();
  }
}

async function hapusDokter(idDokter) {
  if (!confirm(`Yakin ingin menghapus Dokter #${idDokter}?`)) return;
  const res = await fetch(`/api/dokter/${idDokter}`, { method: "DELETE" });
  const data = await res.json();
  if (!res.ok) {
    showAlert(data.error, true);
  } else {
    showAlert(data.message, false);
    await loadData();
  }
}

// ================= KUNJUNGAN & REKAM MEDIS HANDLERS =================
function hitungPendapatanDokter() {
  const idDokter = Number(document.getElementById("selectDokterPendapatan").value);
  const kunjunganSelesaiIds = appData.visits
    .filter(v => v.id_dokter === idDokter && v.status_kunjungan === "Selesai")
    .map(v => v.id_kunjungan);

  const total = appData.records
    .filter(r => kunjunganSelesaiIds.includes(r.id_kunjungan))
    .reduce((sum, r) => sum + Number(r.biaya_jasa_dokter), 0);

  document.getElementById("hasilPendapatanDokter").textContent = formatRupiah(total);
}

function hitungPreviewTagihan() {
  const jasa = Number(document.getElementById("rmBiayaJasa").value || 0);
  const obat = Number(document.getElementById("rmBiayaObat").value || 0);
  document.getElementById("previewTotalTagihan").textContent = formatRupiah(jasa + obat);
}

async function submitKunjungan(e) {
  e.preventDefault();
  const payload = {
    id_pasien: document.getElementById("inputIdPasien").value,
    id_dokter: document.getElementById("inputIdDokter").value,
    keluhan_utama: document.getElementById("inputKeluhan").value
  };
  const res = await fetch("/api/kunjungan", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  if (!res.ok) {
    showAlert(data.error, true);
  } else {
    showAlert(data.message, false);
    document.getElementById("inputKeluhan").value = "";
    await loadData();
  }
}

async function ubahStatus(idKunjungan, statusBaru) {
  const res = await fetch(`/api/kunjungan/${idKunjungan}/status`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ status_kunjungan: statusBaru })
  });
  const data = await res.json();
  if (!res.ok) {
    showAlert(data.error, true);
    await loadData();
  } else {
    showAlert(data.message, false);
    await loadData();
  }
}

async function hapusKunjungan(idKunjungan) {
  if (!confirm(`Yakin ingin menghapus Kunjungan #${idKunjungan}?`)) return;
  const res = await fetch(`/api/kunjungan/${idKunjungan}`, { method: "DELETE" });
  const data = await res.json();
  if (!res.ok) {
    showAlert(data.error, true);
  } else {
    showAlert(data.message, false);
    await loadData();
  }
}

async function submitRekamMedis(e) {
  e.preventDefault();
  const payload = {
    id_kunjungan: document.getElementById("rmIdKunjungan").value,
    diagnosa: document.getElementById("rmDiagnosa").value,
    terapi_obat: document.getElementById("rmTerapi").value,
    biaya_jasa_dokter: document.getElementById("rmBiayaJasa").value,
    biaya_obat: document.getElementById("rmBiayaObat").value
  };
  const res = await fetch("/api/rekam-medis", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  if (!res.ok) {
    showAlert(data.error, true);
  } else {
    showAlert(data.message, false);
    await loadData();
  }
}

async function hapusRekamMedis(idRekamMedis) {
  if (!confirm(`Yakin ingin menghapus Rekam Medis #${idRekamMedis}?`)) return;
  const res = await fetch(`/api/rekam-medis/${idRekamMedis}`, { method: "DELETE" });
  const data = await res.json();
  if (res.ok) {
    showAlert(data.message, false);
    await loadData();
  }
}

async function cekRekamKunjungan() {
  const id = document.getElementById("cekIdKunjungan").value;
  if (!id) return;
  const res = await fetch(`/api/rekam-medis/kunjungan/${id}`);
  const result = await res.json();
  const out = document.getElementById("hasilCekKardinalitas");
  if (!result.found) {
    out.textContent = `None (Kunjungan #${id} belum memiliki rekam medis)`;
  } else {
    out.textContent = `MedicalRecord(id=${result.data.id_rekam_medis}, diagnosa='${result.data.diagnosa}', total=${formatRupiah(result.data.total_tagihan)})`;
  }
}

document.addEventListener("DOMContentLoaded", loadData);