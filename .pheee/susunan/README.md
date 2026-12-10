# Peta Fungsi Web (.pheee/susunan/README.md)

Indeks **Action-to-Function** untuk Surgical Read. Cari aksi di sini, lalu buka HANYA blok terkait.

---

## Halaman (Pages)

| Aksi / Halaman | File | Catatan |
|---|---|---|
| Landing publik | `app/pages/index.vue` | `definePageMeta` + konten hero |
| Login | `app/pages/login.vue` | pakai `useAuth().login()` |
| Registrasi | `app/pages/register.vue` | pakai `useAuth().register()` |
| Dashboard overview | `app/pages/dashboard/index.vue` | `useRelayApi().getOverview()` |
| Statistik pemakaian | `app/pages/dashboard/usage.vue` | `getUsage(hours)` |
| Kuota akun | `app/pages/dashboard/quota.vue` | endpoint `/api/quota` |
| Kelola akun | `app/pages/dashboard/accounts.vue` | `/api/accounts/*` |
| Pengaturan relay | `app/pages/dashboard/relay.vue` | konfigurasi relay |
| Profil pengguna | `app/pages/dashboard/profile.vue` | profil + ganti password |
| Manajemen data | `app/pages/dashboard/data/index.vue` | tabel data |

## Composables

| Aksi | File | Fungsi |
|---|---|---|
| Login user | `app/composables/useAuth.js` | `login({identifier, password})` |
| Registrasi | `app/composables/useAuth.js` | `register(payload)` |
| Verifikasi sesi | `app/composables/useAuth.js` | `verify()` |
| Logout | `app/composables/useAuth.js` | `logout()` |
| Instance axios API bisnis | `app/composables/useApi.js` | `useApi()` |
| Ringkasan statistik | `app/composables/useRelayApi.js` | `getOverview()` |
| Pemakaian per jam | `app/composables/useRelayApi.js` | `getUsage(hours)` |
| Log terakhir | `app/composables/useRelayApi.js` | `getRecentLogs(limit)` |

## Layout & Guard

| Aksi | File | Catatan |
|---|---|---|
| Layout dashboard (sidebar+topbar) | `app/layouts/default.vue` | dipakai `/dashboard/**` |
| Layout auth (login/register) | `app/layouts/auth.vue` | kartu tengah |
| Guard global | `app/middleware/auth.global.js` | `/dashboard` butuh token |
| Plugin auth | `app/plugins/auth.js` | inisialisasi saat app start |

## Komponen

| Aksi | File | Catatan |
|---|---|---|
| Tabel data | `app/components/Table.vue` | sort, pagination, export CSV |
| Dialog konfirmasi | `app/components/ConfirmModal.vue` | dipanggil via `utils/Confirm.js` |
| Toast notifikasi | `app/components/ToastNotification.vue` | via `utils/Notify.js` |
| Input validasi | `app/components/InputValidate.vue` | field + pesan error |
| Select baku | `app/components/Select.vue` | dropdown konsisten |
| Modal API key | `app/components/ApiKeyConnectModal.vue` | sambung provider via key |
| Modal OAuth Codex | `app/components/CodexConnectModal.vue` | alur `/auth/codex/*` |
| Modal OAuth Kiro | `app/components/KiroConnectModal.vue` | alur `/auth/kiro/*` |

## Konfigurasi & Utilitas

| Aksi | File | Catatan |
|---|---|---|
| Menu navigasi | `app/utils/Menus.js` | **satu-satunya** tempat menambah menu |
| Toast helper | `app/utils/Notify.js` | `notify.success/error/info` |
| Konfirmasi helper | `app/utils/Confirm.js` | `confirm({...})` |
| Service layer | `app/lib/MainService.js` | pembungkus panggilan API |
| Tema & token CSS | `app/assets/css/main.css` | DaisyUI semantic tokens |

---

## Aturan Pemakaian

1. Cari aksi di tabel, catat path file.
2. `grep -n "<identifier>" <file>` untuk nomor baris.
3. Baca hanya blok yang relevan.
4. Bila menambah halaman/komponen/fungsi baru, tambahkan barisnya di sini.
