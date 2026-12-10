# State & Store Registry (.pheee/store_state.md)

Proyek ini **tidak memakai Pinia**. State memakai `useState` (Nuxt) + `useCookie`.

---

## 1. Auth State (`app/composables/useAuth.js`)

| Nama | Mekanisme | Umur | Keterangan |
|---|---|---|---|
| `auth_token` | `useCookie('auth_token')` | 7 hari | `path:'/'`, `sameSite:'lax'`, **`secure:false`** (dev) |
| `auth_user` | `useState('auth_user')` | sesi | Profil hasil `/auth/verify` |
| `auth_menus` | `useState('auth_menus')` | sesi | Menu dari server |
| `auth_devices` | `useState('auth_devices')` | sesi | Perangkat aktif |

Fungsi utama: `verify()`, `login({identifier,password})`, `register(payload)`, `logout()`.

**RISIKO:** `secure:false` -> cookie ikut terkirim via HTTP. Di produksi HTTPS wajib `secure:true`.

## 2. API Client (`app/composables/useApi.js`)

- `apiBase` = `config.public.apiBase` (fallback `http://127.0.0.1:8454`).
- Interceptor request: menyisipkan `Authorization: Bearer <token dari cookie>`.
- Interceptor response: pada 401 -> bersihkan `auth_user` & redirect login.
- Instance axios dibuat per-pemanggilan (bukan singleton global).

## 3. Relay Client (`app/composables/useRelayApi.js`)

- `baseURL` = `config.public.relayApiBase` (fallback `https://ai.praktik.web.id`).
- Fungsi: `getOverview()`, `getUsage(hours)`, `getRecentLogs(limit)`.
- Dipakai halaman: `dashboard/index.vue`, `dashboard/usage.vue`, `dashboard/quota.vue`, `dashboard/accounts.vue`.

## 4. Runtime Config (`nuxt.config.js` -> `runtimeConfig.public`)

| Kunci | Env | Default |
|---|---|---|
| `authMode` | `NUXT_PUBLIC_AUTH_MODE` | `standalone` |
| `apiBase` | `NUXT_PUBLIC_API_BASE` | `http://127.0.0.1:8453` |
| `relayApiBase` | `NUXT_PUBLIC_RELAY_API_BASE` | `http://127.0.0.1:3000` |
| `ssoLoginUrl` | `NUXT_PUBLIC_SSO_LOGIN_URL` | `http://localhost:3000` |
| `appUrl` | `NUXT_PUBLIC_APP_URL` | `http://localhost:3001` |

## 5. Route Rules

```js
routeRules: {
  "/api/admin/**": { proxy: "http://127.0.0.1:3000/api/admin/**" }
}
```

## 6. Menu Registry

- File: `app/utils/Menus.js`
- Dipakai sidebar/komponen dashboard.
- **Aturan:** menambah/mengubah menu = edit file ini saja.
