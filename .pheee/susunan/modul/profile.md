# Susunan Modul Bisnis: Profile

- **Target File:** `app/pages/dashboard/profile.vue` (~157 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/pages/dashboard/profile.vue`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Fungsi userName mengalami kendala logika atau error saat dieksekusi** | `userName` | `const userName = computed(() => auth....` | Blok kurung kurawal fungsi `userName` (~20 baris) |
| **Fungsi userEmail mengalami kendala logika atau error saat dieksekusi** | `userEmail` | `const userEmail = computed(() => auth...` | Blok kurung kurawal fungsi `userEmail` (~20 baris) |
| **Fungsi userRole mengalami kendala logika atau error saat dieksekusi** | `userRole` | `const userRole = computed(() => auth....` | Blok kurung kurawal fungsi `userRole` (~20 baris) |
| **Fungsi userInitial mengalami kendala logika atau error saat dieksekusi** | `userInitial` | `const userInitial = computed(() => (u...` | Blok kurung kurawal fungsi `userInitial` (~20 baris) |
| **Sesi tidak terhapus saat pengguna keluar** | `handleLogout` | `const handleLogout = async () =>` | Blok kurung kurawal fungsi `handleLogout` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/pages/dashboard/profile.vue`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
