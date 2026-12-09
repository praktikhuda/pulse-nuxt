<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { RefreshCw, Plus, AlertCircle } from 'lucide-vue-next'

const config = useRuntimeConfig()
const apiBase = config.public.relayApiBase || config.public.apiBase

const loading = ref(true)
const error = ref('')
const accounts = ref<Record<string, any>>({})
const showCodexModal = ref(false)
const togglingId = ref<string | null>(null)

const fetchRelayStatus = async () => {
  loading.value = true
  error.value = ''
  try {
    const res = await fetch(`${apiBase}/api/quota`)
    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`)
    }
    const data = await res.json()
    accounts.value = data.accounts || data || {}
  } catch (err: any) {
    error.value = err?.message || 'Gagal memuat status relay'
  } finally {
    loading.value = false
  }
}

const toggleAccount = async (accountId: string, currentActive: boolean) => {
  togglingId.value = accountId
  try {
    const res = await fetch(`${apiBase}/api/accounts/toggle`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ account_id: accountId, active: !currentActive }),
    })
    if (res.ok) {
      await fetchRelayStatus()
    }
  } finally {
    togglingId.value = null
  }
}

onMounted(fetchRelayStatus)
</script>

<template>
  <div class="mx-auto max-w-full space-y-6 p-4 md:p-6">
    <div class="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
      <div>
        <h1 class="text-xl font-bold text-base-content md:text-2xl">Relay Providers</h1>
        <p class="text-sm text-base-content/70">Kelola akun LLM relay dan koneksi OAuth Codex.</p>
      </div>
      <div class="flex flex-wrap gap-2">
        <button
          type="button"
          class="btn btn-outline btn-sm min-h-[44px] gap-1.5"
          :disabled="loading"
          @click="fetchRelayStatus"
        >
          <RefreshCw class="h-4 w-4" :class="{ 'animate-spin': loading }" />
          <span>Refresh</span>
        </button>
        <button
          type="button"
          class="btn btn-primary btn-sm min-h-[44px] gap-1.5"
          @click="showCodexModal = true"
        >
          <Plus class="h-4 w-4" />
          <span>Connect OpenAI Codex</span>
        </button>
      </div>
    </div>

    <div v-if="loading" class="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
      <div v-for="i in 3" :key="i" class="skeleton h-28 w-full rounded-xl" />
    </div>

    <div v-else-if="error" class="alert alert-error">
      <AlertCircle class="h-5 w-5" />
      <span>{{ error }}</span>
    </div>

    <div
      v-else-if="Object.keys(accounts).length === 0"
      class="rounded-xl border border-base-300 bg-base-200 p-8 text-center text-sm text-base-content/70"
    >
      Belum ada akun provider yang terdaftar.
    </div>

    <div v-else class="overflow-x-auto rounded-xl border border-base-300 bg-base-200">
      <table class="table w-full">
        <thead>
          <tr>
            <th>Account</th>
            <th>Provider</th>
            <th>Email</th>
            <th>Status</th>
            <th class="text-right">Action</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(acc, id) in accounts" :key="id">
            <td class="font-mono text-xs">{{ id }}</td>
            <td>
              <span class="badge badge-outline badge-sm">{{ acc.provider || '-' }}</span>
            </td>
            <td class="text-sm">{{ acc.email || '-' }}</td>
            <td>
              <span
                class="badge badge-sm"
                :class="acc.is_active ? 'badge-success' : 'badge-ghost'"
              >
                {{ acc.is_active ? 'Active' : 'Inactive' }}
              </span>
            </td>
            <td class="text-right">
              <button
                type="button"
                class="btn btn-xs min-h-[44px]"
                :class="acc.is_active ? 'btn-ghost' : 'btn-primary'"
                :disabled="togglingId === id"
                @click="toggleAccount(String(id), Boolean(acc.is_active))"
              >
                {{ acc.is_active ? 'Disable' : 'Enable' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <CodexConnectModal
      :open="showCodexModal"
      @close="showCodexModal = false"
      @connected="fetchRelayStatus"
    />
  </div>
</template>
