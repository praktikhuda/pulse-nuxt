<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue';
import {
  Gauge,
  RefreshCw,
  Power,
  Zap,
  Sparkles,
  ShieldCheck,
  CheckCircle2,
  AlertTriangle,
  Clock,
  Filter,
  Check,
  Server
} from 'lucide-vue-next';
import { useRelayApi } from '~/composables/useRelayApi';

useHead({
  title: 'Quota Tracker',
});

const relayApi = useRelayApi();

const state = ref('loading'); // 'loading' | 'error' | 'empty' | 'ready'
const errorMessage = ref('');
const isRefreshing = ref(false);
const autoRefresh = ref(true);
let timer = null;

const quotas = ref([]);
const selectedProvider = ref('all');
const selectedStatus = ref('all');

const fetchQuotas = async (silent = false) => {
  if (!silent) isRefreshing.value = true;
  try {
    const data = await relayApi.getQuota();
    quotas.value = data.quotas || [];
    if (quotas.value.length === 0) {
      state.value = 'empty';
    } else {
      state.value = 'ready';
    }
  } catch (err) {
    if (state.value !== 'ready') {
      state.value = 'error';
      errorMessage.value = err.response?.data?.error?.message || err.message || 'Gagal memuat kuota akun';
    }
  } finally {
    isRefreshing.value = false;
  }
};

const filteredQuotas = computed(() => {
  return quotas.value.filter((item) => {
    if (selectedProvider.value !== 'all' && item.provider !== selectedProvider.value) {
      return false;
    }
    if (selectedStatus.value === 'active' && !item.is_active) {
      return false;
    }
    if (selectedStatus.value === 'inactive' && item.is_active) {
      return false;
    }
    return true;
  });
});

const handleToggle = async (account) => {
  const targetState = !account.is_active;
  account.is_active = targetState; // Optimistic update
  try {
    await relayApi.toggleAccount(account.account_id, targetState);
  } catch (err) {
    account.is_active = !targetState; // Rollback
    console.error('Toggle account failed:', err);
  }
};

const handleBulkToggle = async (activeState) => {
  for (const acc of quotas.value) {
    if (acc.is_active !== activeState) {
      acc.is_active = activeState;
      await relayApi.toggleAccount(acc.account_id, activeState).catch(() => {});
    }
  }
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
      return Server;
  }
};

const getProviderBadgeClass = (provider) => {
  switch (provider) {
    case 'antigravity':
      return 'badge-primary';
    case 'groq':
      return 'badge-warning';
    case 'codex':
      return 'badge-info';
    case 'kiro':
      return 'badge-secondary';
    default:
      return 'badge-neutral';
  }
};

const formatTimeAgo = (minutes) => {
  if (!minutes || minutes <= 0) return 'segera';
  const hrs = Math.floor(minutes / 60);
  const mins = minutes % 60;
  if (hrs > 0) {
    return `${hrs}j ${mins}m`;
  }
  return `${mins}m`;
};

onMounted(() => {
  fetchQuotas();
});

onUnmounted(() => {
  if (timer) clearInterval(timer);
});
</script>

<template>
  <div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
      <div>
        <h1 class="text-2xl sm:text-3xl font-black text-base-content tracking-tight flex items-center gap-2.5">
          <Gauge class="size-7 text-primary" />
          <span>Quota Tracker</span>
          <span class="badge badge-success badge-sm font-semibold">Passive 0% Ban Risk</span>
        </h1>
        <p class="text-xs sm:text-sm text-base-content/60 mt-1">
          Pantau limit rate, rolling window 5 jam, dan status rotasi akun tanpa web scraping berisiko.
        </p>
      </div>

      <div class="flex items-center gap-2 flex-wrap">
        <button
          @click="handleBulkToggle(false)"
          class="btn btn-outline btn-error btn-xs sm:btn-sm rounded-xl gap-1"
        >
          <Power class="size-3.5" />
          <span>Turn off All</span>
        </button>

        <button
          @click="handleBulkToggle(true)"
          class="btn btn-outline btn-success btn-xs sm:btn-sm rounded-xl gap-1"
        >
          <Check class="size-3.5" />
          <span>Turn on Available</span>
        </button>

        <button
          @click="fetchQuotas(false)"
          class="btn btn-ghost btn-sm rounded-xl border border-base-300 gap-1.5"
          :disabled="isRefreshing"
        >
          <RefreshCw class="size-3.5" :class="{ 'animate-spin': isRefreshing }" />
          <span>Refresh</span>
        </button>
      </div>
    </div>

    <!-- Filters Bar -->
    <div class="flex flex-wrap items-center gap-3 p-3 bg-base-100 border border-base-300/80 rounded-2xl">
      <div class="flex items-center gap-2 text-xs font-semibold text-base-content/70">
        <Filter class="size-3.5" />
        <span>Filter:</span>
      </div>

      <select
        v-model="selectedProvider"
        class="select select-bordered select-xs sm:select-sm rounded-xl"
      >
        <option value="all">Semua Provider</option>
        <option value="antigravity">Antigravity (AG)</option>
        <option value="codex">OpenAI Codex (CX)</option>
        <option value="groq">Groq</option>
        <option value="kiro">Kiro (AWS)</option>
        <option value="openai">OpenAI / Reseller</option>
      </select>

      <select
        v-model="selectedStatus"
        class="select select-bordered select-xs sm:select-sm rounded-xl"
      >
        <option value="all">Semua Status</option>
        <option value="active">Aktif Saja</option>
        <option value="inactive">Nonaktif Saja</option>
      </select>

      <div class="ml-auto text-xs text-base-content/50">
        Menampilkan {{ filteredQuotas.length }} dari {{ quotas.length }} akun
      </div>
    </div>

    <!-- 4-State Rendering -->

    <!-- State 1: Loading Skeleton -->
    <div v-if="state === 'loading'" class="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <div v-for="i in 4" :key="i" class="card bg-base-100 border border-base-300 p-5 rounded-3xl space-y-4">
        <div class="flex items-center justify-between">
          <div class="skeleton h-6 w-36 rounded-lg"></div>
          <div class="skeleton h-6 w-16 rounded-full"></div>
        </div>
        <div class="space-y-2">
          <div class="skeleton h-4 w-full rounded"></div>
          <div class="skeleton h-4 w-4/5 rounded"></div>
        </div>
      </div>
    </div>

    <!-- State 2: Error -->
    <div v-else-if="state === 'error'" class="card bg-error/10 border border-error/30 p-8 rounded-3xl text-center space-y-4">
      <AlertTriangle class="size-12 text-error mx-auto" />
      <h3 class="text-lg font-bold text-error">Terjadi Kendala Memuat Data Quota</h3>
      <p class="text-sm text-base-content/70 max-w-md mx-auto">{{ errorMessage }}</p>
      <button @click="fetchQuotas(false)" class="btn btn-error btn-sm rounded-xl gap-2">
        <RefreshCw class="size-4" />
        <span>Coba Lagi</span>
      </button>
    </div>

    <!-- State 3: Empty -->
    <div v-else-if="state === 'empty' || filteredQuotas.length === 0" class="card bg-base-100 border border-base-300 p-12 rounded-3xl text-center space-y-3">
      <Server class="size-12 text-base-content/30 mx-auto" />
      <h3 class="text-base font-bold text-base-content">Tidak Ada Akun Ditemukan</h3>
      <p class="text-xs text-base-content/60">Tidak ada akun kredensial yang cocok dengan filter yang dipilih.</p>
    </div>

    <!-- State 4: Ready Grid -->
    <div v-else class="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <div
        v-for="item in filteredQuotas"
        :key="item.account_id"
        class="card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs transition-all hover:border-primary/40 space-y-4"
        :class="{ 'opacity-60 bg-base-200/50': !item.is_active }"
      >
        <!-- Card Top Bar -->
        <div class="flex items-start justify-between gap-3">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 rounded-2xl bg-base-200 flex items-center justify-center text-primary">
              <component :is="getProviderIcon(item.provider)" class="size-5" />
            </div>
            <div>
              <div class="flex items-center gap-2">
                <span class="font-bold text-base text-base-content capitalize">{{ item.provider }}</span>
                <span class="badge badge-xs uppercase font-mono font-bold" :class="getProviderBadgeClass(item.provider)">
                  {{ item.kode || item.provider }}
                </span>
              </div>
              <p class="text-xs text-base-content/60 font-mono mt-0.5 truncate max-w-xs">
                {{ item.email || item.account_id }}
              </p>
            </div>
          </div>

          <div class="flex items-center gap-2">
            <!-- Health Status Badge -->
            <span
              v-if="!item.is_active"
              class="badge badge-ghost badge-sm text-xs font-medium"
            >
              Nonaktif
            </span>
            <span
              v-else-if="item.health_status === 'healthy'"
              class="badge badge-success badge-soft badge-sm text-xs font-semibold gap-1"
            >
              <CheckCircle2 class="size-3" />
              <span>Healthy</span>
            </span>
            <span
              v-else-if="item.health_status === 'cooling_down'"
              class="badge badge-warning badge-soft badge-sm text-xs font-semibold gap-1"
            >
              <Clock class="size-3" />
              <span>Cooling Down</span>
            </span>

            <!-- Power Toggle -->
            <input
              type="checkbox"
              :checked="item.is_active"
              @change="handleToggle(item)"
              class="toggle toggle-primary toggle-sm"
              title="Aktifkan / Pause Akun"
            />
          </div>
        </div>

        <!-- Quota Progress Metric -->
        <div class="space-y-2 bg-base-200/50 rounded-2xl p-3 border border-base-300/50">
          <div class="flex items-center justify-between text-xs">
            <span class="font-medium text-base-content/80 flex items-center gap-1.5">
              <Clock class="size-3.5 text-base-content/50" />
              <span>Rolling Window (5 Jam)</span>
            </span>
            <span class="font-mono font-bold text-base-content">
              {{ item.requests_5h }} / {{ item.limit_5h }} req
            </span>
          </div>

          <!-- Progress Bar -->
          <div class="w-full bg-base-300 rounded-full h-2 overflow-hidden">
            <div
              class="h-full transition-all duration-500 rounded-full"
              :class="item.requests_5h >= item.limit_5h ? 'bg-error' : item.requests_5h > (item.limit_5h * 0.8) ? 'bg-warning' : 'bg-success'"
              :style="{ width: `${Math.min(100, Math.round((item.requests_5h / (item.limit_5h || 1)) * 100))}%` }"
            ></div>
          </div>

          <div class="flex items-center justify-between text-[11px] text-base-content/50">
            <span>
              Tersisa: {{ Math.max(0, item.limit_5h - item.requests_5h) }} request
            </span>
            <span v-if="item.reset_in_minutes > 0">
              Reset dalam {{ formatTimeAgo(item.reset_in_minutes) }}
            </span>
            <span v-else class="text-success font-medium">
              Siap digunakan 100%
            </span>
          </div>
        </div>

        <!-- Token Warmer Status -->
        <div class="flex items-center justify-between text-xs pt-1 border-t border-base-200 text-base-content/60">
          <span class="flex items-center gap-1.5">
            <Zap class="size-3.5 text-warning" />
            <span>Token Warmer:</span>
            <span class="font-medium text-base-content">{{ item.warmer_status }}</span>
          </span>
          <span v-if="item.warmer_expires_in > 0" class="font-mono text-[11px]">
            Exp in {{ Math.round(item.warmer_expires_in / 60) }}m
          </span>
        </div>
      </div>
    </div>
  </div>
</template>
