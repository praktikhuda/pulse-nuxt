<script setup lang="ts">
import { ref, watch } from 'vue'
import { Copy, Check, Loader2, X, ExternalLink } from 'lucide-vue-next'

const props = defineProps<{
  open: boolean
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'connected', payload: { account: string; email: string }): void
}>()

const config = useRuntimeConfig()
const apiBase = config.public.relayApiBase || config.public.apiBase

const loadingStart = ref(false)
const submitting = ref(false)
const authUrl = ref('')
const callbackUrl = ref('')
const copied = ref(false)
const errorMsg = ref('')

const startOAuth = async () => {
  loadingStart.value = true
  errorMsg.value = ''
  callbackUrl.value = ''
  try {
    const res = await fetch(`${apiBase}/auth/codex/start`)
    const data = await res.json()
    if (!res.ok || !data.auth_url) {
      throw new Error(data.error || 'Gagal memulai OAuth Codex')
    }
    authUrl.value = data.auth_url
    window.open(data.auth_url, 'codex_oauth', 'width=520,height=680')
  } catch (err: any) {
    errorMsg.value = err?.message || 'Gagal menghubungi server'
  } finally {
    loadingStart.value = false
  }
}

watch(
  () => props.open,
  (isOpen) => {
    if (isOpen) {
      startOAuth()
    } else {
      authUrl.value = ''
      callbackUrl.value = ''
      errorMsg.value = ''
      copied.value = false
    }
  }
)

const copyAuthUrl = async () => {
  if (!authUrl.value) return
  try {
    await navigator.clipboard.writeText(authUrl.value)
    copied.value = true
    setTimeout(() => {
      copied.value = false
    }, 2000)
  } catch {
    errorMsg.value = 'Gagal menyalin URL ke clipboard'
  }
}

const submitCallback = async () => {
  if (!callbackUrl.value.trim()) {
    errorMsg.value = 'Tempel URL callback terlebih dahulu'
    return
  }
  submitting.value = true
  errorMsg.value = ''
  try {
    const res = await fetch(`${apiBase}/auth/codex/callback`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ callback_url: callbackUrl.value.trim() }),
    })
    const data = await res.json()
    if (!res.ok) {
      throw new Error(data.error || 'Gagal menghubungkan akun Codex')
    }
    emit('connected', { account: data.account, email: data.email })
    emit('close')
  } catch (err: any) {
    errorMsg.value = err?.message || 'Terjadi kesalahan saat verifikasi callback'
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
        <h3 class="text-base font-semibold text-base-content">Connect OpenAI Codex</h3>
        <button
          type="button"
          class="btn btn-ghost btn-sm btn-square min-h-[44px] min-w-[44px]"
          aria-label="Tutup modal"
          @click="emit('close')"
        >
          <X class="h-4 w-4" />
        </button>
      </div>

      <div class="mb-4 flex items-center gap-2.5 rounded-lg border border-base-300 bg-base-100 px-3 py-2.5 text-sm text-base-content/80">
        <Loader2 class="h-4 w-4 animate-spin text-warning" />
        <span>Waiting for popup authorization...</span>
      </div>

      <div class="divider text-xs uppercase tracking-wider text-base-content/50">
        Or paste callback URL manually
      </div>

      <div class="space-y-4">
        <div>
          <label class="mb-1.5 block text-xs font-medium text-base-content/80">
            Step 1: Open this URL in your browser
          </label>
          <div class="flex gap-2">
            <input
              type="text"
              readonly
              :value="loadingStart ? 'Membuat URL...' : authUrl"
              class="input input-bordered input-sm w-full min-h-[44px] font-mono text-xs"
            />
            <button
              type="button"
              class="btn btn-outline btn-sm min-h-[44px] gap-1.5"
              :disabled="!authUrl"
              @click="copyAuthUrl"
            >
              <Check v-if="copied" class="h-4 w-4 text-success" />
              <Copy v-else class="h-4 w-4" />
              <span>{{ copied ? 'Copied' : 'Copy' }}</span>
            </button>
          </div>
          <a
            v-if="authUrl"
            :href="authUrl"
            target="_blank"
            rel="noopener noreferrer"
            class="mt-1.5 inline-flex items-center gap-1 text-xs text-primary hover:underline"
          >
            <ExternalLink class="h-3 w-3" />
            Buka ulang di tab baru
          </a>
        </div>

        <div>
          <label class="mb-1.5 block text-xs font-medium text-base-content/80">
            Step 2: Paste the callback URL here
          </label>
          <p class="mb-1.5 text-xs text-base-content/60">
            After authorization, copy the full URL from your browser.
          </p>
          <input
            v-model="callbackUrl"
            type="text"
            placeholder="https://.../callback?code=..."
            class="input input-bordered w-full min-h-[44px] font-mono text-xs"
            @keydown.enter.prevent="submitCallback"
          />
        </div>

        <p v-if="errorMsg" class="text-xs text-error">
          {{ errorMsg }}
        </p>

        <div class="flex justify-end gap-2 pt-1">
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
            :disabled="submitting || !callbackUrl.trim()"
            @click="submitCallback"
          >
            <Loader2 v-if="submitting" class="h-4 w-4 animate-spin" />
            <span>Connect</span>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
