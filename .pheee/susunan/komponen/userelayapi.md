# Susunan Komponen / Layanan: Userelayapi

- **Target File:** `app/composables/useRelayApi.js` (~59 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/composables/useRelayApi.js`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Fungsi useRelayApi mengalami kendala logika atau error saat dieksekusi** | `useRelayApi` | `export const useRelayApi = () =>` | Blok kurung kurawal fungsi `useRelayApi` (~20 baris) |
| **Data tidak muncul / response kosong / query timeout** | `getOverview` | `const getOverview = async () =>` | Blok kurung kurawal fungsi `getOverview` (~20 baris) |
| **Data tidak muncul / response kosong / query timeout** | `getUsage` | `const getUsage = async (hours = 24) =>` | Blok kurung kurawal fungsi `getUsage` (~20 baris) |
| **Data tidak muncul / response kosong / query timeout** | `getRecentLogs` | `const getRecentLogs = async (limit = ...` | Blok kurung kurawal fungsi `getRecentLogs` (~20 baris) |
| **Data tidak muncul / response kosong / query timeout** | `getQuota` | `const getQuota = async () =>` | Blok kurung kurawal fungsi `getQuota` (~20 baris) |
| **Fungsi toggleAccount mengalami kendala logika atau error saat dieksekusi** | `toggleAccount` | `const toggleAccount = async (accountI...` | Blok kurung kurawal fungsi `toggleAccount` (~20 baris) |
| **Data tidak muncul / response kosong / query timeout** | `getModels` | `const getModels = async (scope = '') =>` | Blok kurung kurawal fungsi `getModels` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/composables/useRelayApi.js`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
