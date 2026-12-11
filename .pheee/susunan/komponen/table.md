# Susunan Komponen / Layanan: Table

- **Target File:** `app/components/Table.vue` (~526 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/components/Table.vue`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Validasi gagal / data baru tidak tersimpan ke database** | `loadData` | `const loadData = async () =>` | Blok kurung kurawal fungsi `loadData` (~20 baris) |
| **Arah pengurutan kolom terbalik / tidak bereaksi** | `handleSort` | `const handleSort = (key) =>` | Blok kurung kurawal fungsi `handleSort` (~20 baris) |
| **Fungsi processedData mengalami kendala logika atau error saat dieksekusi** | `processedData` | `const processedData = computed(() =>` | Blok kurung kurawal fungsi `processedData` (~20 baris) |
| **Fungsi displayTotalRecords mengalami kendala logika atau error saat dieksekusi** | `displayTotalRecords` | `const displayTotalRecords = computed(...` | Blok kurung kurawal fungsi `displayTotalRecords` (~20 baris) |
| **Fungsi exportToCsv mengalami kendala logika atau error saat dieksekusi** | `exportToCsv` | `const exportToCsv = () =>` | Blok kurung kurawal fungsi `exportToCsv` (~20 baris) |
| **Ganti nomor halaman pagination macet** | `totalPages` | `const totalPages = computed(() =>` | Blok kurung kurawal fungsi `totalPages` (~20 baris) |
| **Ganti nomor halaman pagination macet** | `visiblePages` | `const visiblePages = computed(() =>` | Blok kurung kurawal fungsi `visiblePages` (~20 baris) |
| **Ganti nomor halaman pagination macet** | `changePage` | `const changePage = (page) =>` | Blok kurung kurawal fungsi `changePage` (~20 baris) |
| **Fungsi handlePagination mengalami kendala logika atau error saat dieksekusi** | `handlePagination` | `const handlePagination = (dir) =>` | Blok kurung kurawal fungsi `handlePagination` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/components/Table.vue`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
