# Susunan Komponen / Layanan: Select

- **Target File:** `app/components/Select.vue` (~190 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/components/Select.vue`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Fungsi isOpen mengalami kendala logika atau error saat dieksekusi** | `isOpen` | `watch(isOpen, async (newVal) =>` | Blok kurung kurawal fungsi `isOpen` (~20 baris) |
| **Fungsi selectedLabel mengalami kendala logika atau error saat dieksekusi** | `selectedLabel` | `const selectedLabel = computed(() =>` | Blok kurung kurawal fungsi `selectedLabel` (~20 baris) |
| **Pencarian lambat / kata kunci tidak memfilter hasil** | `filteredOptions` | `const filteredOptions = computed(() =>` | Blok kurung kurawal fungsi `filteredOptions` (~20 baris) |
| **Fungsi isSelected mengalami kendala logika atau error saat dieksekusi** | `isSelected` | `const isSelected = (opt) =>` | Blok kurung kurawal fungsi `isSelected` (~20 baris) |
| **Fungsi selectOption mengalami kendala logika atau error saat dieksekusi** | `selectOption` | `const selectOption = (opt) =>` | Blok kurung kurawal fungsi `selectOption` (~20 baris) |
| **Gagal menghapus data / dependensi relasi mengunci** | `removeTag` | `const removeTag = (val) =>` | Blok kurung kurawal fungsi `removeTag` (~20 baris) |
| **Fungsi close mengalami kendala logika atau error saat dieksekusi** | `close` | `const close = (e) =>` | Blok kurung kurawal fungsi `close` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/components/Select.vue`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
