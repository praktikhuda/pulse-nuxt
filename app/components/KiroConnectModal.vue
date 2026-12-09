<script setup lang="ts">
import { ref, watch, onUnmounted } from 'vue'
import { Copy, Check, Loader2, X, ExternalLink } from 'lucide-vue-next'

const props = defineProps<{
  open: boolean
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'connected', payload: { account: string }): void
}>()

const config = useRuntimeConfig()
const apiBase = config.public.relayApiBase || config.public.apiBase

const loadingStart = ref(false)
const userCode = ref('')
const verifyUrl = ref('')
const sessionId = ref('')
const copied = ref(false)
const errorMsg = ref('')
let pollTimer: ReturnType<typeof setInterval> | null = null

const stopPolling = () => {
  if (pollTimer) {
    clearInterval(pollTimer)
    pollTimer = null
  }
}

const pollStatus = async () => {
  if (!sessionId.value) return
  try {
    const res = await fetch(`${apiBase}/auth/kiro/poll`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId.value }),
    })
    const data = await res.json()
    if (res.ok && data.status === 'connected') {
      stopPolling()
      emit('connected', { account: data.account })
      emit('close')
    } else if (!res.ok && data.error) {
      stopPolling()
      errorMsg.value = data.error
    }
  } catch {
    // ignore transient network errors while polling
  }
}

const startDeviceFlow = async () => {
  loadingStart.value = true
  errorMsg.value = ''
  userCode.value = ''
  verifyUrl.value = ''
  sessionId.value = ''
  stopPolling()
  try {
    const res = await fetch(`${apiBase}/auth/kiro/start`)
    const data = await res.json()
    if (!res.ok || !data.session_id) {
      throw new Error(data.error || 'Gagal memulai login Kiro')
    }
    sessionId.value = data.session_id
    userCode.value = data.user_code
    verifyUrl.value = data.verification_url
    window.open(data.verification_url, 'kiro_oauth', 'width=520,height=680')
    pollTimer = setInterval(pollStatus, Math.max((data.interval || 3) * 1000, 2500))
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
      startDeviceFlow()
    } else {
      stopPolling()
      userCode.value = ''
      verifyUrl.value = ''
      sessionId.value = ''
      errorMsg.value = ''
      copied.value = false
    }
  }
)

onUnmounted(stopPolling)

const copyCode = async () => {
  if (!userCode.value) return
  try {
    await navigator.clipboard.writeText(userCode.value)
    copied.value = true
    setTimeout(() => {
      copied.value = false
    }, 2000)
  } catch {
    errorMsg.value = 'Gagal menyalin kode'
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
        <h3 class="text-base font-semibold text-base-content">Connect Kiro (AWS Builder ID)</h3>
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
        <span>Menunggu konfirmasi di browser...</span>
      </div>

      <div class="space-y-4">
        <div>
          <label class="mb-1.5 block text-xs font-medium text-base-content/80">
            Kode Verifikasi
          </label>
          <div class="flex gap-2">
            <input
              type="text"
              readonly
              :value="loadingStart ? 'Memuat...' : userCode"
              class="input input-bordered w-full min-h-[44px] text-center font-mono text-base font-bold tracking-widest"
            />
            <button
              type="button"
              class="btn btn-outline min-h-[44px] gap-1.5"
              :disabled="!userCode"
              @click="copyCode"
            >
              <Check v-if="copied" class="h-4 w-4 text-success" />
              <Copy v-else class="h-4 w-4" />
              <span>{{ copied ? 'Copied' : 'Copy' }}</span>
            </button>
          </div>
        </div>

        <a
          v-if="verifyUrl"
          :href="verifyUrl"
          target="_blank"
          rel="noopener noreferrer"
          class="btn btn-primary w-full min-h-[44px] gap-2"
        >
          <ExternalLink class="h-4 w-4" />
          <span>Buka Halaman Login AWS</span>
        </a>

        <p v-if="errorMsg" class="text-xs text-error">
          {{ errorMsg }}
        </p>

        <div class="flex justify-end pt-1">
          <button
            type="button"
            class="btn btn-ghost min-h-[44px]"
            @click="emit('close')"
          >
            Cancel
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
