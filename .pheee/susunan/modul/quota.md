# Susunan Modul Bisnis: Quota

- **Target File:** `app/pages/dashboard/quota.vue` (~356 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/pages/dashboard/quota.vue`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Data tidak muncul / response kosong / query timeout** | `fetchQuotas` | `const fetchQuotas = async (silent = f...` | Blok kurung kurawal fungsi `fetchQuotas` (~20 baris) |
| **Pencarian lambat / kata kunci tidak memfilter hasil** | `filteredQuotas` | `const filteredQuotas = computed(() =>` | Blok kurung kurawal fungsi `filteredQuotas` (~20 baris) |
| **Fungsi handleToggle mengalami kendala logika atau error saat dieksekusi** | `handleToggle` | `const handleToggle = async (account) =>` | Blok kurung kurawal fungsi `handleToggle` (~20 baris) |
| **Fungsi handleBulkToggle mengalami kendala logika atau error saat dieksekusi** | `handleBulkToggle` | `const handleBulkToggle = async (activ...` | Blok kurung kurawal fungsi `handleBulkToggle` (~20 baris) |
| **Data tidak muncul / response kosong / query timeout** | `getProviderIcon` | `const getProviderIcon = (provider) =>` | Blok kurung kurawal fungsi `getProviderIcon` (~20 baris) |
| **Data tidak muncul / response kosong / query timeout** | `getProviderBadgeClass` | `const getProviderBadgeClass = (provid...` | Blok kurung kurawal fungsi `getProviderBadgeClass` (~20 baris) |
| **Fungsi formatTimeAgo mengalami kendala logika atau error saat dieksekusi** | `formatTimeAgo` | `const formatTimeAgo = (minutes) =>` | Blok kurung kurawal fungsi `formatTimeAgo` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/pages/dashboard/quota.vue`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
