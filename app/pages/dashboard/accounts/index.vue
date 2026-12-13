<script setup>
import { ref, onMounted } from 'vue';
import {
  KeyRound,
  RefreshCw,
  Power,
  Zap,
  Sparkles,
  ShieldCheck,
  CheckCircle2,
  Server,
  Cpu,
  Plus,
  Play,
  Copy,
  Check
} from 'lucide-vue-next';
import { useRelayApi } from '~/composables/useRelayApi';

const showCodexModal = ref(false);
const showKiroModal = ref(false);
const showApiKeyModal = ref(false);

useHead({
  title: 'Akun & Kredensial',
});

const relayApi = useRelayApi();

const isLoading = ref(true);
const quotas = ref([]);
const modelsByScope = ref({});
const copiedKey = ref('');

const fetchAccounts = async () => {
  isLoading.value = true;
  try {
    const data = await relayApi.getQuota();
    quotas.value = data.quotas || [];

    // Fetch models for each scope
    const [agModels, cxModels, groqModels, krModels] = await Promise.all([
      relayApi.getModels('ag').catch(() => ({ data: [] })),
      relayApi.getModels('cx').catch(() => ({ data: [] })),
      relayApi.getModels('groq').catch(() => ({ data: [] })),
      relayApi.getModels('kr').catch(() => ({ data: [] })),
    ]);

    modelsByScope.value = {
      ag: agModels.data?.map(m => m.id) || [],
      cx: cxModels.data?.map(m => m.id) || [],
      groq: groqModels.data?.map(m => m.id) || [],
      kr: krModels.data?.map(m => m.id) || [],
    };
  } finally {
    isLoading.value = false;
  }
};

const handleToggle = async (acc) => {
  const targetState = !acc.is_active;
  acc.is_active = targetState;
  try {
    await relayApi.toggleAccount(acc.account_id, targetState);
  } catch (err) {
    acc.is_active = !targetState;
  }
};

const handleDelete = async (acc) => {
  if (!confirm(`Hapus akun/model "${acc.account_id}"?`)) return;
  try {
    const config = useRuntimeConfig();
    const apiBase = config.public.relayApiBase || config.public.apiBase;
    const res = await fetch(`${apiBase}/api/accounts/delete`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ account_id: acc.account_id }),
    });
    if (res.ok) {
      await fetchAccounts();
    }
  } catch (err) {
    console.error('Gagal menghapus akun:', err);
  }
};

const copyToClipboard = (text, id) => {
  navigator.clipboard.writeText(text);
  copiedKey.value = id;
  setTimeout(() => {
    copiedKey.value = '';
  }, 2000);
};

const getProviderIcon = (provider) => {
  switch (provider) {
    case 'antigravity':
      return Sparkles;
    case 'groq':
      return Zap;
    case 'codex':
      return ShieldCheck;
    default:
      return Cpu;
  }
};

onMounted(() => {
  fetchAccounts();
});
</script>

<template>
  <div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
      <div>
        <h1 class="text-2xl sm:text-3xl font-black text-base-content tracking-tight flex items-center gap-2.5">
          <KeyRound class="size-7 text-primary" />
          <span>Akun & Kredensial AI Relay</span>
        </h1>
        <p class="text-xs sm:text-sm text-base-content/60 mt-1">
          Kelola token upstream, background warmer, rotasi multi-akun, dan katalog model per-engine.
        </p>
      </div>

      <div class="flex flex-wrap items-center gap-2">
        <button
          @click="fetchAccounts"
          class="btn btn-ghost btn-sm rounded-xl border border-base-300 gap-1.5"
          :disabled="isLoading"
        >
          <RefreshCw class="size-3.5" :class="{ 'animate-spin': isLoading }" />
          <span>Refresh</span>
        </button>
        <button
          @click="showCodexModal = true"
          class="btn btn-primary btn-sm rounded-xl gap-1.5"
        >
          <Plus class="size-3.5" />
          <span>Connect OpenAI Codex</span>
        </button>
        <button
          @click="showKiroModal = true"
          class="btn btn-secondary btn-sm rounded-xl gap-1.5"
        >
          <Plus class="size-3.5" />
          <span>Connect Kiro</span>
        </button>
        <button
          @click="showApiKeyModal = true"
          class="btn btn-accent btn-sm rounded-xl gap-1.5"
        >
          <Plus class="size-3.5" />
          <span>Connect API Key</span>
        </button>
      </div>
    </div>

    <!-- Providers Grid (9Router style) -->
    <div class="p-4 rounded-3xl bg-base-100 border border-base-300/80 space-y-3">
      <div class="text-xs font-bold text-base-content/70 uppercase tracking-wider">
        Providers
      </div>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
        <NuxtLink
          v-for="prov in [
            { id: 'codex', label: 'OpenAI Codex', desc: 'OAuth OpenAI Codex & GPT-6 Luna', count: (quotas || []).filter(a => a.provider === 'codex').length },
            { id: 'kiro', label: 'Kiro', desc: 'OAuth AWS Kiro & Claude Sonnet/Haiku', count: (quotas || []).filter(a => a.provider === 'kiro').length },
            { id: 'apikey', label: 'API Key', desc: 'Groq, AISubs, Rinsdev & Custom OpenAI', count: (quotas || []).filter(a => a.provider !== 'codex' && a.provider !== 'kiro').length },
          ]"
          :key="prov.id"
          :to="`/dashboard/accounts/${prov.id}`"
          class="p-4 rounded-2xl bg-base-200/50 border border-base-300/50 hover:border-primary/50 hover:bg-base-200 transition-all flex items-center justify-between gap-3 cursor-pointer"
        >
          <div>
            <div class="font-bold text-sm text-base-content">{{ prov.label }}</div>
            <p class="text-[11px] text-base-content/60 mt-0.5">{{ prov.desc }}</p>
            <div class="mt-2 text-xs font-mono">
              <span v-if="prov.count > 0" class="text-emerald-400">● {{ prov.count }} Connected</span>
              <span v-else class="text-base-content/40">No connections</span>
            </div>
          </div>
          <span class="text-base-content/40 text-xs">→</span>
        </NuxtLink>
      </div>
    </div>

    <!-- Accounts Cards List -->
    <div v-if="isLoading" class="space-y-4">
      <div v-for="i in 3" :key="i" class="card bg-base-100 border border-base-300 p-5 rounded-3xl skeleton h-32"></div>
    </div>

    <div v-else class="space-y-4">
      <div
        v-for="acc in quotas"
        :key="acc.account_id"
        class="card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs transition-all hover:border-primary/40 space-y-4"
        :class="{ 'opacity-60 bg-base-200/50': !acc.is_active }"
      >
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 rounded-2xl bg-base-200 flex items-center justify-center text-primary shrink-0">
              <component :is="getProviderIcon(acc.provider)" class="size-5" />
            </div>
            <div>
              <div class="flex items-center gap-2 flex-wrap">
                <span class="font-bold text-base text-base-content">{{ acc.account_id }}</span>
                <span class="badge badge-xs badge-neutral uppercase font-mono font-bold">{{ acc.provider }}</span>
                <span v-if="acc.kode" class="badge badge-xs badge-primary font-mono">Prefix: {{ acc.kode }}</span>
              </div>
              <p class="text-xs text-base-content/60 font-mono mt-0.5">
                {{ acc.email || 'Tanpa email (API Key Upstream)' }}
              </p>
            </div>
          </div>

          <div class="flex items-center gap-3 self-end sm:self-auto">
            <button
              type="button"
              @click="handleDelete(acc)"
              class="btn btn-ghost btn-xs text-error hover:bg-error/10 min-h-[36px]"
              title="Hapus akun/model"
            >
              Hapus
            </button>
            <div class="text-right text-xs">
              <span class="block text-[11px] text-base-content/50">Token Warmer</span>
              <span class="font-semibold" :class="acc.warmer_status === 'Fresh' ? 'text-success' : 'text-base-content/60'">
                {{ acc.warmer_status }}
              </span>
            </div>

            <input
              type="checkbox"
              :checked="acc.is_active"
              @change="handleToggle(acc)"
              class="toggle toggle-primary toggle-sm"
              title="Aktifkan / Pause Akun"
            />
          </div>
        </div>

        <!-- Models Catalog Accordion / Pills -->
        <div v-if="modelsByScope[acc.kode] && modelsByScope[acc.kode].length > 0" class="pt-3 border-t border-base-200">
          <div class="text-[11px] font-semibold text-base-content/60 mb-2">
            Model Terkoneksi (Prefix /{{ acc.kode }}/v1):
          </div>
          <div class="flex flex-wrap gap-1.5">
            <span
              v-for="modelName in modelsByScope[acc.kode]"
              :key="modelName"
              class="badge badge-sm badge-ghost font-mono text-[11px]"
            >
              {{ modelName }}
            </span>
          </div>
        </div>
      </div>
    </div>
    <CodexConnectModal
      :open="showCodexModal"
      @close="showCodexModal = false"
      @connected="fetchAccounts"
    />
    <KiroConnectModal
      :open="showKiroModal"
      @close="showKiroModal = false"
      @connected="fetchAccounts"
    />
    <ApiKeyConnectModal
      :open="showApiKeyModal"
      @close="showApiKeyModal = false"
      @connected="fetchAccounts"
    />
  </div>
</template>
