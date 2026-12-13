<script setup>
import { Plus, RefreshCw, ArrowLeft } from 'lucide-vue-next'

// definePageMeta({ layout: 'dashboard' })

const route = useRoute()
const config = useRuntimeConfig()
const providerType = computed(() => String(route.params.provider || 'codex').toLowerCase())

const providerMeta = computed(() => {
  if (providerType.value === 'codex') {
    return { title: 'OpenAI Codex', desc: 'Kelola akun OAuth OpenAI Codex', btn: 'Connect OpenAI Codex' }
  }
  if (providerType.value === 'kiro') {
    return { title: 'Kiro', desc: 'Kelola akun OAuth AWS Kiro', btn: 'Connect Kiro' }
  }
  return { title: 'API Key', desc: 'Kelola akun API Key (Groq, AISubs, Rinsdev, dll.)', btn: 'Connect API Key' }
})

const loading = ref(true)
const allAccounts = ref([])
const showCodex = ref(false)
const showKiro = ref(false)
const showApiKey = ref(false)

const filteredAccounts = computed(() => {
  return allAccounts.value.filter((a) => {
    if (providerType.value === 'codex') return a.provider === 'codex'
    if (providerType.value === 'kiro') return a.provider === 'kiro'
    return a.provider !== 'codex' && a.provider !== 'kiro'
  })
})

async function fetchAccounts() {
  loading.value = true
  try {
    const res = await fetch(`${config.public.relayApiBase}/api/quota`)
    if (res.ok) {
      const data = await res.json()
      allAccounts.value = data.quotas || []
    }
  } finally {
    loading.value = false
  }
}

function openConnectModal() {
  if (providerType.value === 'codex') showCodex.value = true
  else if (providerType.value === 'kiro') showKiro.value = true
  else showApiKey.value = true
}

async function toggleAccount(acc) {
  await fetch(`${config.public.relayApiBase}/api/accounts/toggle`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ account_id: acc.account_id, is_active: !acc.is_active }),
  })
  await fetchAccounts()
}

async function deleteAccount(acc) {
  if (!confirm(`Hapus akun ${acc.account_id}?`)) return
  await fetch(`${config.public.relayApiBase}/api/accounts/delete`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ account_id: acc.account_id }),
  })
  await fetchAccounts()
}

onMounted(fetchAccounts)
</script>

<template>
  <div class="space-y-6">
    <div class="flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-3">
        <NuxtLink to="/dashboard/accounts" class="btn btn-sm btn-ghost rounded-xl">
          <ArrowLeft class="size-4" />
        </NuxtLink>
        <div>
          <h1 class="text-lg font-bold text-base-content">{{ providerMeta.title }}</h1>
          <p class="text-xs text-base-content/60">{{ providerMeta.desc }}</p>
        </div>
      </div>

      <div class="flex items-center gap-2">
        <button @click="fetchAccounts" class="btn btn-sm btn-ghost rounded-xl">
          <RefreshCw class="size-3.5" :class="{ 'animate-spin': loading }" />
        </button>
        <button @click="openConnectModal" class="btn btn-sm btn-primary rounded-xl gap-1.5">
          <Plus class="size-3.5" />
          <span>{{ providerMeta.btn }}</span>
        </button>
      </div>
    </div>

    <div v-if="loading" class="p-8 text-center text-xs text-base-content/50">Memuat akun...</div>
    <div v-else-if="filteredAccounts.length === 0" class="p-8 rounded-3xl bg-base-100 border border-base-300/80 text-center text-xs text-base-content/50">
      Belum ada akun {{ providerMeta.title }} yang terhubung.
    </div>
    <div v-else class="space-y-3">
      <div
        v-for="acc in filteredAccounts"
        :key="acc.account_id"
        class="p-4 rounded-2xl bg-base-100 border border-base-300/80 flex flex-wrap items-center justify-between gap-3"
      >
        <div>
          <div class="flex items-center gap-2">
            <span class="font-bold text-sm text-base-content">{{ acc.account_id }}</span>
            <span class="badge badge-xs badge-ghost uppercase">{{ acc.provider }}</span>
            <span class="badge badge-xs badge-primary">Prefix: {{ acc.kode }}</span>
          </div>
          <div class="text-xs text-base-content/60 mt-0.5">{{ acc.email || '-' }}</div>
        </div>
        <div class="flex items-center gap-3">
          <button @click="deleteAccount(acc)" class="btn btn-xs btn-ghost text-error">Hapus</button>
          <input type="checkbox" class="toggle toggle-sm toggle-primary" :checked="acc.is_active" @change="toggleAccount(acc)" />
        </div>
      </div>
    </div>

    <CodexConnectModal :open="showCodex" @close="showCodex = false" @connected="fetchAccounts" />
    <KiroConnectModal :open="showKiro" @close="showKiro = false" @connected="fetchAccounts" />
    <ApiKeyConnectModal :open="showApiKey" @close="showApiKey = false" @connected="fetchAccounts" />
  </div>
</template>
