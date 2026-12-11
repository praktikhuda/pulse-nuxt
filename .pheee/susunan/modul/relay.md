# Susunan Modul Bisnis: Relay

- **Target File:** `app/pages/dashboard/relay.vue` (~142 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/pages/dashboard/relay.vue`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Data tidak muncul / response kosong / query timeout** | `fetchRelayStatus` | `const fetchRelayStatus = async () =>` | Blok kurung kurawal fungsi `fetchRelayStatus` (~20 baris) |
| **Fungsi toggleAccount mengalami kendala logika atau error saat dieksekusi** | `toggleAccount` | `const toggleAccount = async (accountI...` | Blok kurung kurawal fungsi `toggleAccount` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/pages/dashboard/relay.vue`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
