# Data & API Contracts - Sisi Klien (.pheee/contracts.md)

Kontrak konsumsi API oleh frontend Pulse.

---

## 1. Envelope yang Diharapkan

Backend mengirim envelope seragam:

```json
{
  "status": true,
  "message": "...",
  "data": {},
  "metadata": { "page": 1, "limit": 10, "total": 0, "total_pages": 0 }
}
```

Aturan klien:
- Selalu baca payload dari `res.data.data`, bukan `res.data`.
- `data` daftar kosong harus `[]`; jangan asumsikan `null`.
- `status: false` berarti error bisnis meski HTTP 200.

---

## 2. Dua Sumber API di Frontend

| Composable | Config key | Target | Kegunaan |
|---|---|---|---|
| `useApi.js` | `apiBase` (`NUXT_PUBLIC_API_BASE`) | API bisnis `pulse-golang` | auth, user |
| `useRelayApi.js` | `relayApiBase` (`NUXT_PUBLIC_RELAY_API_BASE`) | Gateway relay | stats, quota, accounts |

`nuxt.config.js` juga mem-proxy `/api/admin/**` ke `127.0.0.1:3000` (dev).

---

## 3. Endpoint yang Dikonsumsi

### Auth (via `useApi` + `useAuth`)
| Method | Path | Fungsi komposabel |
|---|---|---|
| POST | `/auth/login` | `login()` |
| POST | `/auth/register` | `register()` |
| GET | `/auth/verify` | `verify()` |
| POST | `/auth/logout` | `logout()` |

### Relay (via `useRelayApi`)
| Method | Path | Fungsi komposabel |
|---|---|---|
| GET | `/api/stats/overview` | `getOverview()` |
| GET | `/api/stats/usage?hours=` | `getUsage(hours)` |
| GET | `/api/stats/recent?limit=` | `getRecentLogs(limit)` |
| ALL | `/api/quota` | Kuota akun |
| ALL | `/api/accounts/*` | Kelola akun |
| ALL | `/api/admin/login`, `/api/admin/me` | Admin relay |

---

## 4. State Klien (Composables, bukan Pinia)

| State | Tipe | Lokasi | Catatan |
|---|---|---|---|
| `auth_token` | cookie | `useCookie('auth_token')` | `secure:false` (dev) - WAJIB `true` di produksi |
| `auth_user` | `useState` | `useAuth` | Profil user hasil `/auth/verify` |
| `auth_menus` | `useState` | `useAuth` | Menu dinamis dari server (jika ada) |
| `auth_devices` | `useState` | `useAuth` | Perangkat aktif |

Tidak ada Pinia di proyek ini; state memakai Nuxt `useState` + `useCookie`.

---

## 5. Guard Rute

`app/middleware/auth.global.js`:
- Tanpa token + mengakses `/dashboard*` -> `navigateTo('/login')`.
- Sudah login + mengakses `/login` atau `/register` -> `navigateTo('/dashboard')`.

**PITFALL:** saat `nuxt generate` (prerender), middleware global berjalan tanpa cookie. Bila menambah redirect baru, WAJIB guard `if (import.meta.prerender) return` agar tidak menghasilkan stub meta-refresh.
