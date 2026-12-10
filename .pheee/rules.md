# Master Agent Core Rules & Protocol (.pheee/rules.md)

Hukum operasional mutlak proyek **Pulse Web** (Nuxt 4). Wajib dipatuhi sebelum dan selama mengeksekusi instruksi.

---

## 1. Identitas & Batas Proyek

- Proyek: **Pulse Web** - dashboard & landing untuk gateway relay LLM.
- Repo: `praktikhuda/pulse-nuxt` (terpisah dari `praktikhuda/pulse-golang`).
- Stack baku: **Nuxt 4**, Vue 3 `<script setup>`, Tailwind v4 + DaisyUI v5, axios.
- Backend: `pulse-golang`. Gateway relay: `ai.praktik.web.id`.
- Domain: `pulse.praktik.web.id`.

## 2. Efisiensi Token & Surgical Read (WAJIB)

1. **DILARANG membaca satu berkas penuh** (`.vue`, `.js`) dengan `cat` / read full.
2. Gunakan `grep -n` berbasis identifier, lalu buka HANYA rentang baris blok tersebut.
3. Peta halaman/komponen ada di `.pheee/susunan/README.md`. Baca dulu.
4. Jangan menyalin dump kode besar ke chat; laporkan path + rentang baris.

## 3. Konvensi Nuxt Proyek Ini

- **Zona publik:** `pages/index.vue`, `pages/login.vue`, `pages/register.vue`.
- **Zona terproteksi:** `pages/dashboard/**` dengan `layouts/default.vue` + guard `middleware/auth.global.js`.
- Halaman HANYA berisi konten; navbar/sidebar ada di `layouts/`. Dilarang hardcode header/sidebar di page.
- Menu navigasi WAJIB dari `app/utils/Menus.js` (config-driven). Untuk menambah menu, **hanya** edit file itu - jangan merombak komponen sidebar/navbar.
- Warna WAJIB semantic token DaisyUI (`bg-base-100`, `bg-base-200`, `text-primary`, `border-base-200`). Dilarang arbitrary hex / `bg-gray-100` / `bg-emerald-500`.
- Kartu: `card bg-base-100 border border-base-200/80 shadow-sm rounded-2xl`.
- Tabel: `overflow-x-auto rounded-xl border border-base-200 bg-base-100` + `table table-zebra` + 4 state (skeleton/empty/error/ready).

## 4. Aturan Auth (PENTING)

- Token saat ini disimpan di `useCookie('auth_token', { secure: false })` - **`secure: false` hanya untuk dev HTTP**.
- Untuk produksi HTTPS, `secure` WAJIB `true`.
- Dilarang menambah penyimpanan token baru di `localStorage` tanpa persetujuan eksplisit; pola yang dianjurkan adalah cookie HttpOnly dari backend.
- Jangan pernah mencetak isi token/kredensial ke chat atau log.

## 5. Build & Deploy

- Situs ini **SSG** (`npm run generate`). Jangan ubah ke SSR tanpa instruksi.
- Build di container `node:22-alpine` (Nuxt 4 butuh Node 22; Node 20 gagal di rolldown/oxc).
- Perintah: `docker run --rm -v /mnt/ssd/workspaces/pulse:/w -w /w/web -e NODE_OPTIONS="--max-old-space-size=1536" node:22-alpine sh -c "npm run generate"`.
- Artefak: `web/.output/public`. Deploy ke STB 200 folder `/home/samsul/workspaces/pulse/public` (isi ulang folder yang sama, JANGAN swap inode).
- Setelah deploy: `docker service update --force --detalse pulse_pulse-fe`, lalu verifikasi HTTP + md5.

## 6. Integritas Kode

- Wajib lolos build tanpa error sebelum menyatakan selesai.
- Bebas unused import; jangan tinggalkan `console.log` debug.
- Setiap penambahan halaman/komponen wajib memperbarui `.pheee/susunan/`, `structure.md`, `changelog.md`.

## 7. Larangan Mutlak

- Dilarang commit/push tanpa persetujuan eksplisit.
- Dilarang mengubah `package.json` / `nuxt.config.js` (dependensi) tanpa izin.
- Dilarang mengklaim "berhasil" tanpa bukti build/HTTP nyata.
