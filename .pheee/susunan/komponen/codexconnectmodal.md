# Susunan Komponen / Layanan: Codexconnectmodal

- **Target File:** `app/components/CodexConnectModal.vue` (~202 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/components/CodexConnectModal.vue`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Autentikasi gagal / token kedaluwarsa / sesi tidak tersimpan** | `startOAuth` | `const startOAuth = async () =>` | Blok kurung kurawal fungsi `startOAuth` (~20 baris) |
| **Autentikasi gagal / token kedaluwarsa / sesi tidak tersimpan** | `copyAuthUrl` | `const copyAuthUrl = async () =>` | Blok kurung kurawal fungsi `copyAuthUrl` (~20 baris) |
| **Data tidak muncul / response kosong / query timeout** | `submitCallback` | `const submitCallback = async () =>` | Blok kurung kurawal fungsi `submitCallback` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/components/CodexConnectModal.vue`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
