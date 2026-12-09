# [Nama Proyek Frontend]

Aplikasi antarmuka web modern yang dibangun menggunakan Nuxt / Vue 3 dengan fokus pada performa reaktif, tata letak prediktif (*4-State Visual Rendering*), dan efisiensi antarmuka pengguna.

---

## ⚙️ Prasyarat Sistem

Sebelum menjalankan aplikasi di lingkungan lokal, pastikan perangkat Anda telah terinstal:
- **Node.js:** Versi 20 LTS atau lebih baru (`node -v`)
- **Package Manager:** `npm` (atau `pnpm` / `yarn` sesuai konfigurasi proyek)

---

## 🚀 Panduan Setup & Menjalankan Lokal

### 1. Kloning Repositori
```bash
git clone <url-repositori>
cd <nama-folder-proyek>
```

### 2. Konfigurasi Lingkungan (`.env`)
Salin berkas template environment:
```bash
cp .env.example .env
```
> Buka file `.env` dan sesuaikan variabel kunci seperti `API_BASE_URL` ke endpoint backend lokal Anda.

### 3. Instal Dependensi
```bash
npm install
```

### 4. Jalankan Server Pengembangan (Dev Mode)
```bash
npm run dev
```
Aplikasi akan aktif di: **`http://localhost:3000`**

### 5. Build untuk Produksi
```bash
npm run build
npm run preview
```

---

## 🤖 Standar Pengembangan & AI Agent

Proyek ini terintegrasi dengan sistem kontrol **Google Antigravity & .pheee Brain**:
- **Panduan Agen AI:** [**`AGENTS.md`**](./AGENTS.md)
- **Aturan Rekayasa Frontend:** [**`.pheee/rules.md`**](./.pheee/rules.md)
- **Peta Modul & Komponen:** [**`.pheee/susunan/README.md`**](./.pheee/susunan/README.md)
- **Alur Pengujian (3 Tahapan):** [**`.pheee/testing.md`**](./.pheee/testing.md)
- **Kamus Perintah:** [**`.pheee/command.md`**](./.pheee/command.md)
