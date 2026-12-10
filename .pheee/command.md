# Agent Command Triggers & Execution Protocols (.pheee/command.md)

Batasan izin tindakan berdasarkan kata kunci prompt pengguna.

---

### 1. `init-pheee` (Inisialisasi Konteks)
- **Izin:** Memindai codebase untuk mengisi `.pheee/`: `structure.md`, `contracts.md`, `store_state.md`, `susunan/README.md`, `changelog.md`.
- **Status:** sudah diinisialisasi.

### 2. `init-ulang`
- **Izin:** Memperbarui `rules.md` + `command.md` tanpa menghapus `susunan/`.

### 3. `test <target>`
- **Izin:** `npx vitest run <target>` atau `npm run test` bila tersedia.
- **Aturan:** DILARANG menyatakan berhasil sebelum exit code 0.

### 4. `build`
- **Izin:** `npm run generate` di container `node:22-alpine` + verifikasi `.output/public`.
- **Aturan:** Laporkan exit code nyata; jangan asumsi.

### 5. `catat-rules <deskripsi>`
- **Izin:** Mempromosikan insiden menjadi pasal permanen di `rules.md`.

### 6. `update-susunan`
- **Izin:** Menyegarkan `susunan/` + `structure.md` setelah halaman/komponen baru.

### 7. `deploy`
- **Izin:** Transfer artefak ke STB 200 + force-update service + verifikasi HTTP.
- **Aturan:** Backup folder `public` dulu, isi ulang folder yang sama (jangan swap), verifikasi md5 + HTTP 200.

---

## Matriks Izin

| Kata kunci | Boleh ubah kode? | Boleh build? | Boleh deploy? |
|---|---|---|---|
| `analisa`, `cek`, `baca` | TIDAK | TIDAK | TIDAK |
| `buatkan`, `tambah halaman` | TIDAK (sajikan rencana dulu) | TIDAK | TIDAK |
| `setuju`, `oke`, `lanjut` | YA | YA | TIDAK |
| `build`, `test` | TIDAK | YA | TIDAK |
| `deploy`, `rilis` | TIDAK | YA | YA |
| `catat-rules` | YA (hanya `.pheee/`) | TIDAK | TIDAK |

## Aturan Tambahan Frontend

- Menambah menu navigasi: **hanya** edit `app/utils/Menus.js`.
- Dilarang menaruh `<header>`/`<footer>`/sidebar di file page; gunakan layout.
- Dilarang memakai arbitrary color class; pakai semantic token DaisyUI.
