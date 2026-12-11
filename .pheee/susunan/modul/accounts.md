# Susunan Modul Bisnis: Accounts

- **Target File:** `app/pages/dashboard/accounts.vue` (~279 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/pages/dashboard/accounts.vue`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Data tidak muncul / response kosong / query timeout** | `fetchAccounts` | `const fetchAccounts = async () =>` | Blok kurung kurawal fungsi `fetchAccounts` (~20 baris) |
| **Fungsi handleToggle mengalami kendala logika atau error saat dieksekusi** | `handleToggle` | `const handleToggle = async (acc) =>` | Blok kurung kurawal fungsi `handleToggle` (~20 baris) |
| **Gagal menghapus data / dependensi relasi mengunci** | `handleDelete` | `const handleDelete = async (acc) =>` | Blok kurung kurawal fungsi `handleDelete` (~20 baris) |
| **Fungsi copyToClipboard mengalami kendala logika atau error saat dieksekusi** | `copyToClipboard` | `const copyToClipboard = (text, id) =>` | Blok kurung kurawal fungsi `copyToClipboard` (~20 baris) |
| **Data tidak muncul / response kosong / query timeout** | `getProviderIcon` | `const getProviderIcon = (provider) =>` | Blok kurung kurawal fungsi `getProviderIcon` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/pages/dashboard/accounts.vue`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
