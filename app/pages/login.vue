<script setup lang="ts">
import { ref } from 'vue'
import { Lock, User, Loader2 } from 'lucide-vue-next'

definePageMeta({
  layout: false,
})

useHead({
  title: "Masuk Admin",
  meta: [{ name: "robots", content: "noindex, nofollow" }],
});

const config = useRuntimeConfig()
const apiBase = config.public.relayApiBase || config.public.apiBase

const username = ref('')
const password = ref('')
const loading = ref(false)
const errorMsg = ref('')

const handleLogin = async () => {
  if (!username.value.trim() || !password.value) {
    errorMsg.value = 'Username dan password wajib diisi'
    return
  }
  loading.value = true
  errorMsg.value = ''
  try {
    const res = await fetch(`${apiBase}/api/admin/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include',
      body: JSON.stringify({
        username: username.value.trim(),
        password: password.value,
      }),
    })
    const data = await res.json()
    if (!res.ok || !data.authenticated) {
      throw new Error(data.error?.message || 'Username atau password salah')
    }
    await navigateTo('/dashboard', { replace: true })
  } catch (err: any) {
    errorMsg.value = err?.message || 'Gagal login'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="flex min-h-screen bg-[#090C0A] text-[#F3F4F6]">
    <!-- Left Brand Panel (Desktop) -->
    <div class="hidden lg:flex lg:w-1/2 flex-col justify-between border-r border-[#1E2922] p-8 xl:p-12 select-none">
      <div class="font-mono text-[11px] uppercase tracking-[0.2em] text-[#6B7280]">
        ONE ENDPOINT &middot; MULTI MODELS &middot; UNIFIED GATEWAY
      </div>

      <div class="text-7xl xl:text-8xl font-bold tracking-tighter text-[#1E2922] leading-none">
        PULSE
      </div>
    </div>

    <!-- Right Sign-in Panel -->
    <div class="flex w-full lg:w-1/2 flex-col items-center justify-center p-6 sm:p-10">
      <div class="w-full max-w-sm">
        <!-- Brand Header -->
        <div class="mb-6 flex items-center gap-3">
          <div class="flex h-9 w-9 items-center justify-center rounded-lg border border-[#1E2922] bg-[#111613] font-mono text-sm font-bold text-[#34D399]">
            P
          </div>
          <div>
            <div class="text-sm font-semibold leading-none text-[#F3F4F6]">PULSE AI Gateway</div>
            <div class="mt-1 font-mono text-[10px] uppercase tracking-wider text-[#6B7280]">ADMIN PORTAL</div>
          </div>
        </div>

        <h1 class="text-2xl font-bold tracking-tight text-[#F3F4F6]">Sign in</h1>
        <p class="mt-1.5 text-xs leading-relaxed text-[#9CA3AF]">
          Masuk dengan akun admin. Sesi dilindungi HttpOnly cookie dan hanya dapat diakses oleh Anda.
        </p>

        <form class="mt-6 space-y-4" @submit.prevent="handleLogin">
          <div>
            <label class="mb-1.5 block text-xs font-medium text-[#D1D5DB]">Username</label>
            <div class="relative">
              <User class="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-[#6B7280]" />
              <input
                v-model="username"
                type="text"
                autocomplete="username"
                placeholder="admin"
                class="w-full min-h-[44px] rounded-lg border border-[#1E2922] bg-[#111613] pl-9 pr-3 text-sm text-[#F3F4F6] placeholder-[#6B7280] focus:border-[#34D399] focus:outline-none"
              />
            </div>
          </div>

          <div>
            <label class="mb-1.5 block text-xs font-medium text-[#D1D5DB]">Password</label>
            <div class="relative">
              <Lock class="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-[#6B7280]" />
              <input
                v-model="password"
                type="password"
                autocomplete="current-password"
                placeholder="••••••••"
                class="w-full min-h-[44px] rounded-lg border border-[#1E2922] bg-[#111613] pl-9 pr-3 text-sm text-[#F3F4F6] placeholder-[#6B7280] focus:border-[#34D399] focus:outline-none"
              />
            </div>
          </div>

          <p v-if="errorMsg" class="rounded-md border border-red-500/20 bg-red-500/10 px-3 py-2 text-xs text-red-400">
            {{ errorMsg }}
          </p>

          <button
            type="submit"
            class="relay-btn-primary flex w-full min-h-[44px] items-center justify-center gap-2 text-sm cursor-pointer disabled:opacity-50"
            :disabled="loading"
          >
            <Loader2 v-if="loading" class="h-4 w-4 animate-spin" />
            <span>Sign in</span>
          </button>
        </form>
      </div>
    </div>
  </div>
</template>
