# Struktur Projek Web Pulse

```
pulse/web/
├── nuxt.config.js               # runtimeConfig.public, routeRules proxy /api/admin/**, tailwind vite plugin
├── package.json                 # Nuxt 4.4, Tailwind 4.3, DaisyUI 5.5, axios, lucide
├── tsconfig.json
├── .env.example                 # PORT, AUTH_MODE, API_BASE, SSO_LOGIN_URL, APP_URL
├── AGENTS.md                    # Direktif agent (protokol masuk + surgical read)
├── README.md
│
├── app/
│   ├── app.vue                  # Root: NuxtLayout + NuxtPage + Toast/Confirm global
│   ├── error.vue                # Halaman error (404/500)
│   │
│   ├── layouts/
│   │   ├── default.vue          # Layout dashboard (sidebar + topbar)
│   │   └── auth.vue             # Layout login/register
│   │
│   ├── pages/
│   │   ├── index.vue            # Landing (publik)
│   │   ├── login.vue            # Login (publik, layout auth)
│   │   ├── register.vue         # Registrasi (publik, layout auth)
│   │   └── dashboard/
│   │       ├── index.vue        # Overview statistik relay
│   │       ├── usage.vue        # Pemakaian per jam
│   │       ├── quota.vue        # Kuota akun upstream
│   │       ├── accounts.vue     # Kelola akun provider
│   │       ├── relay.vue        # Pengaturan relay
│   │       ├── profile.vue      # Profil pengguna
│   │       └── data/index.vue   # Manajemen data
│   │
│   ├── components/
│   │   ├── ApiKeyConnectModal.vue   # Modal sambung via API key
│   │   ├── CodexConnectModal.vue    # Modal OAuth Codex
│   │   ├── KiroConnectModal.vue     # Modal OAuth Kiro
│   │   ├── ConfirmModal.vue         # Dialog konfirmasi global
│   │   ├── InputValidate.vue        # Input dengan validasi
│   │   ├── Select.vue               # Select baku
│   │   ├── Table.vue                # Tabel data (sort/pagination/export)
│   │   └── ToastNotification.vue    # Toast global
│   │
│   ├── composables/
│   │   ├── useApi.js            # axios -> API bisnis, interceptor token + 401
│   │   ├── useAuth.js           # login/register/verify/logout + cookie auth_token
│   │   └── useRelayApi.js       # axios -> gateway relay (/api/stats/*)
│   │
│   ├── middleware/
│   │   └── auth.global.js       # Guard: /dashboard butuh token, /login saat login -> /dashboard
│   │
│   ├── plugins/
│   │   └── auth.js              # Plugin inisialisasi auth saat app start
│   │
│   ├── utils/
│   │   ├── Menus.js             # KONFIGURASI MENU (config-driven)
│   │   ├── Notify.js            # Helper toast
│   │   └── Confirm.js           # Helper dialog konfirmasi
│   │
│   ├── lib/
│   │   └── MainService.js       # Service layer
│   │
│   └── assets/css/main.css      # Tailwind + DaisyUI theme tokens
│
├── public/                      # Aset statis (favicon, dsb.)
│
└── .pheee/                      # Protokol konteks agent (DI-GITIGNORE, hanya lokal)
    ├── rules.md
    ├── command.md
    ├── contracts.md
    ├── store_state.md
    ├── structure.md
    ├── changelog.md
    └── susunan/README.md
```

## Dua Zona Akses

| Zona | Rute | Layout | Auth |
|---|---|---|---|
| Publik | `/`, `/login`, `/register` | `auth` / `default` | tidak perlu |
| Terproteksi | `/dashboard/**` | `default` | wajib token |

## Catatan

- `.pheee/` di-gitignore -> dokumentasi ini hanya ada di working copy server.
- Tidak ada Pinia; state memakai `useState` + `useCookie`.
- `routeRules` mem-proxy `/api/admin/**` ke `127.0.0.1:3000` (dev).
