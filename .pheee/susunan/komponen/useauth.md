# Susunan Komponen / Layanan: Useauth

- **Target File:** `app/composables/useAuth.js` (~117 baris)
- **Tanggung Jawab:** Menyediakan fungsionalitas dan logika bisnis pada berkas `app/composables/useAuth.js`.
- **Peta Fungsi:** Diekstrak otomatis oleh `scan-susunan` untuk mendukung Surgical Read Protocol.

---

### 🗺️ Peta Navigasi Fitur & Kasus Masalah (Action-to-Function Table)

| Fitur / Gejala Masalah | Fungsi Target | Signature Anchor | Yang Perlu Dibaca Agen |
| :--- | :--- | :--- | :--- |
| **Autentikasi gagal / token kedaluwarsa / sesi tidak tersimpan** | `useAuth` | `﻿export const useAuth = () =>` | Blok kurung kurawal fungsi `useAuth` (~20 baris) |
| **Autentikasi gagal / token kedaluwarsa / sesi tidak tersimpan** | `authMode` | `const authMode = computed(() => confi...` | Blok kurung kurawal fungsi `authMode` (~20 baris) |
| **Autentikasi gagal / token kedaluwarsa / sesi tidak tersimpan** | `isAuthenticated` | `const isAuthenticated = computed(() =...` | Blok kurung kurawal fungsi `isAuthenticated` (~20 baris) |
| **Fungsi verify mengalami kendala logika atau error saat dieksekusi** | `verify` | `const verify = async () =>` | Blok kurung kurawal fungsi `verify` (~20 baris) |
| **Autentikasi gagal / token kedaluwarsa / sesi tidak tersimpan** | `login` | `const login = async (` | Blok kurung kurawal fungsi `login` (~20 baris) |
| **Fungsi register mengalami kendala logika atau error saat dieksekusi** | `register` | `const register = async (payload) =>` | Blok kurung kurawal fungsi `register` (~20 baris) |
| **Sesi tidak terhapus saat pengguna keluar** | `logout` | `const logout = async () =>` | Blok kurung kurawal fungsi `logout` (~20 baris) |

---

### 🎯 Prosedur Surgical Read Agen:
1. Temukan baris fitur atau gejala masalah pada tabel navigasi di atas.
2. Dapatkan `Signature Anchor`.
3. Buka **HANYA rentang kurung kurawal { ... } dari fungsi target** di `app/composables/useAuth.js`.
4. **DILARANG membaca keseluruhan berkas kode secara utuh** demi efisiensi token dan akurasi implementasi.
