# Susunan Modul Bisnis: Data - Index

- **Target File:** `app/pages/dashboard/data/index.vue` (~332 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/pages/dashboard/data/index.vue`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Fungsi loadInitialData mengalami kendala logika atau error saat dieksekusi** | `loadInitialData` | `const loadInitialData = async () =>` | Blok kurung kurawal fungsi `loadInitialData` (~20 baris) |
| **Validasi gagal / data baru tidak tersimpan ke database** | `openCreateModal` | `const openCreateModal = () =>` | Blok kurung kurawal fungsi `openCreateModal` (~20 baris) |
| **Perubahan data tidak terupdate / payload tidak valid** | `handleEdit` | `const handleEdit = (row) =>` | Blok kurung kurawal fungsi `handleEdit` (~20 baris) |
| **Validasi gagal / data baru tidak tersimpan ke database** | `handleSave` | `const handleSave = () =>` | Blok kurung kurawal fungsi `handleSave` (~20 baris) |
| **Gagal menghapus data / dependensi relasi mengunci** | `handleDelete` | `const handleDelete = async (row) =>` | Blok kurung kurawal fungsi `handleDelete` (~20 baris) |
| **Endpoint mengembalikan status 404 atau 500** | `handleRefresh` | `const handleRefresh = async () =>` | Blok kurung kurawal fungsi `handleRefresh` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/pages/dashboard/data/index.vue`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
