<script setup lang="ts">
import { ref, watch } from 'vue'
import { Loader2, X, KeyRound } from 'lucide-vue-next'

const props = defineProps<{
  open: boolean
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'connected', payload: { account_id: string }): void
}>()

const config = useRuntimeConfig()
const apiBase = config.public.relayApiBase || config.public.apiBase

const providerDefaults: Record<string, string> = {
  aisubs: 'https://api.aisubs.id/v1',
  rinsdev: 'https://api.rinsdev.cloud/v1',
  openai: 'https://api.openai.com/v1',
  openai_compatible: '',
}

const provider = ref('aisubs')
const apiKey = ref('')
const baseUrl = ref(providerDefaults.aisubs)
const email = ref('')
const submitting = ref(false)
const errorMsg = ref('')

watch(provider, (val) => {
  baseUrl.value = providerDefaults[val] ?? ''
})

watch(
  () => props.open,
  (isOpen) => {
    if (!isOpen) {
      apiKey.value = ''
      email.value = ''
      errorMsg.value = ''
    }
  }
)

const submit = async () => {
  if (!apiKey.value.trim()) {
    errorMsg.value = 'API Key wajib diisi'
    return
  }
  submitting.value = true
  errorMsg.value = ''
  try {
    const res = await fetch(`${apiBase}/api/accounts/add`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        provider: provider.value,
        api_key: apiKey.value.trim(),
        base_url: baseUrl.value.trim(),
        email: email.value.trim(),
      }),
    })
    const data = await res.json()
    if (!res.ok) {
      throw new Error(data.error?.message || data.error || 'Gagal menambahkan API Key')
    }
    emit('connected', { account_id: data.account_id })
    emit('close')
  } catch (err: any) {
    errorMsg.value = err?.message || 'Terjadi kesalahan'
  } finally {
    submitting.value = false
  }
}
</script>

<template>
  <div
    v-if="open"
    class="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4"
    @click.self="emit('close')"
  >
    <div class="w-full max-w-md rounded-xl border border-base-300 bg-base-200 p-5 shadow-2xl">
      <div class="mb-4 flex items-center justify-between">
        <h3 class="flex items-center gap-2 text-base font-semibold text-base-content">
          <KeyRound class="h-4 w-4 text-primary" />
          <span>Connect API Key</span>
        </h3>
        <button
          type="button"
          class="btn btn-ghost btn-sm btn-square min-h-[44px] min-w-[44px]"
          aria-label="Tutup modal"
          @click="emit('close')"
        >
          <X class="h-4 w-4" />
        </button>
      </div>

      <div class="space-y-3.5">
        <div>
          <label class="mb-1 block text-xs font-medium text-base-content/80">Provider</label>
          <Select
            v-model="provider"
            :options="[
              { id: 'aisubs', name: 'AISubs (sub)' },
              { id: 'rinsdev', name: 'Rinsdev (ris)' },
              { id: 'openai', name: 'OpenAI Official' },
              { id: 'openai_compatible', name: 'OpenAI Compatible' }
            ]"
            label-key="name"
            value-key="id"
          />
        </div>

        <div>
          <label class="mb-1 block text-xs font-medium text-base-content/80">API Key</label>
          <input
            v-model="apiKey"
            type="password"
            placeholder="sk-..."
            class="input input-bordered w-full min-h-[44px] font-mono text-xs"
          />
        </div>

        <div>
          <label class="mb-1 block text-xs font-medium text-base-content/80">Base URL</label>
          <input
            v-model="baseUrl"
            type="text"
            placeholder="https://api.aisubs.id/v1"
            class="input input-bordered w-full min-h-[44px] font-mono text-xs"
          />
        </div>

        <div>
          <label class="mb-1 block text-xs font-medium text-base-content/80">Label / Catatan (Opsional)</label>
          <input
            v-model="email"
            type="text"
            placeholder="misal: aisubs-cadangan"
            class="input input-bordered w-full min-h-[44px] text-xs"
            @keydown.enter.prevent="submit"
          />
        </div>

        <p v-if="errorMsg" class="text-xs text-error">
          {{ errorMsg }}
        </p>

        <div class="flex justify-end gap-2 pt-2">
          <button
            type="button"
            class="btn btn-ghost min-h-[44px]"
            :disabled="submitting"
            @click="emit('close')"
          >
            Cancel
          </button>
          <button
            type="button"
            class="btn btn-primary min-h-[44px]"
            :disabled="submitting || !apiKey.trim()"
            @click="submit"
          >
            <Loader2 v-if="submitting" class="h-4 w-4 animate-spin" />
            <span>Connect</span>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
