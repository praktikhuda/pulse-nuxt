# Susunan Modul Bisnis: Usage

- **Target File:** `app/pages/dashboard/usage.vue` (~322 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/pages/dashboard/usage.vue`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Data tidak muncul / response kosong / query timeout** | `fetchData` | `const fetchData = async (silent = fal...` | Blok kurung kurawal fungsi `fetchData` (~20 baris) |
| **Fungsi formatNumber mengalami kendala logika atau error saat dieksekusi** | `formatNumber` | `const formatNumber = (num) =>` | Blok kurung kurawal fungsi `formatNumber` (~20 baris) |
| **Fungsi formatLatency mengalami kendala logika atau error saat dieksekusi** | `formatLatency` | `const formatLatency = (ms) =>` | Blok kurung kurawal fungsi `formatLatency` (~20 baris) |
| **Fungsi formatTimeAgo mengalami kendala logika atau error saat dieksekusi** | `formatTimeAgo` | `const formatTimeAgo = (isoString) =>` | Blok kurung kurawal fungsi `formatTimeAgo` (~20 baris) |
| **Fungsi maxChartValue mengalami kendala logika atau error saat dieksekusi** | `maxChartValue` | `const maxChartValue = computed(() =>` | Blok kurung kurawal fungsi `maxChartValue` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/pages/dashboard/usage.vue`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
