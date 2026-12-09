<script setup>
import { ref, onMounted } from 'vue';
import {
  Activity,
  Gauge,
  KeyRound,
  RefreshCw,
  Sparkles,
  Zap,
  ShieldCheck,
  CheckCircle2,
  Clock,
  ChevronRight,
  TrendingUp,
  Cpu,
  Server
} from 'lucide-vue-next';
import { useRelayApi } from '~/composables/useRelayApi';

useHead({
  title: 'AI Relay Overview',
});

const relayApi = useRelayApi();

const isLoading = ref(true);
const overview = ref({
  total_requests: 0,
  success_requests: 0,
  error_requests: 0,
  total_input_tokens: 0,
  total_output_tokens: 0,
  total_cached_tokens: 0,
  avg_latency_ms: 0,
  success_rate: 100,
  engine_status: {},
});

const recentLogs = ref([]);
const quotas = ref([]);

const loadDashboard = async () => {
  isLoading.value = true;
  try {
    const [ov, logs, q] = await Promise.all([
      relayApi.getOverview().catch(() => ({})),
      relayApi.getRecentLogs(5).catch(() => ({ logs: [] })),
      relayApi.getQuota().catch(() => ({ quotas: [] })),
    ]);

    overview.value = { ...overview.value, ...ov };
    recentLogs.value = logs.logs || [];
    quotas.value = q.quotas || [];
  } finally {
    isLoading.value = false;
  }
};

const formatNumber = (num) => new Intl.NumberFormat('id-ID').format(num || 0);

const formatLatency = (ms) => {
  if (!ms || ms === 0) return '0ms';
  if (ms >= 1000) return `${(ms / 1000).toFixed(2)}s`;
  return `${ms}ms`;
};

onMounted(() => {
  loadDashboard();
});
</script>

<template>
  <div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
      <div>
        <h1 class="text-2xl sm:text-3xl font-extrabold text-base-content tracking-tight flex items-center gap-2.5">
          <span>Ringkasan AI Relay Hub</span>
          <span class="badge badge-primary badge-outline text-xs">Live Gateway</span>
        </h1>
        <p class="text-xs sm:text-sm text-base-content/60 mt-1">
          Gateway relay multi-engine (Antigravity, Codex, Groq, Kiro) dengan rotasi akun dan zero ban risk.
        </p>
      </div>

      <button
        @click="loadDashboard"
        class="btn btn-ghost btn-sm rounded-xl border border-base-300 gap-1.5 self-start sm:self-auto"
        :disabled="isLoading"
      >
        <RefreshCw class="size-3.5" :class="{ 'animate-spin': isLoading }" />
        <span>Refresh</span>
      </button>
    </div>

    <!-- 4 Stats Cards -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <!-- Total Requests -->
      <div class="card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold text-base-content/60 uppercase">Total Requests</span>
          <div class="w-9 h-9 rounded-2xl bg-primary/10 text-primary flex items-center justify-center">
            <Activity class="size-5" />
          </div>
        </div>
        <div v-if="isLoading" class="skeleton h-8 w-20 rounded-lg mt-2"></div>
        <div v-else class="text-2xl font-black text-base-content mt-2">{{ formatNumber(overview.total_requests) }}</div>
        <div class="flex items-center gap-1 text-xs text-success font-medium mt-1">
          <CheckCircle2 class="size-3" />
          <span>{{ overview.success_rate.toFixed(1) }}% success rate</span>
        </div>
      </div>

      <!-- Total Tokens In/Out -->
      <div class="card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold text-base-content/60 uppercase">Tokens Processed</span>
          <div class="w-9 h-9 rounded-2xl bg-info/10 text-info flex items-center justify-center">
            <TrendingUp class="size-5" />
          </div>
        </div>
        <div v-if="isLoading" class="skeleton h-8 w-24 rounded-lg mt-2"></div>
        <div v-else class="text-2xl font-black text-base-content mt-2">
          {{ formatNumber(overview.total_input_tokens + overview.total_output_tokens) }}
        </div>
        <div class="flex items-center gap-1 text-xs text-info font-medium mt-1">
          <span>{{ formatNumber(overview.total_cached_tokens) }} cached</span>
        </div>
      </div>

      <!-- Active Accounts -->
      <div class="card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold text-base-content/60 uppercase">Akun Upstream</span>
          <div class="w-9 h-9 rounded-2xl bg-success/10 text-success flex items-center justify-center">
            <KeyRound class="size-5" />
          </div>
        </div>
        <div v-if="isLoading" class="skeleton h-8 w-16 rounded-lg mt-2"></div>
        <div v-else class="text-2xl font-black text-base-content mt-2">
          {{ quotas.filter(q => q.is_active).length }} / {{ quotas.length }}
        </div>
        <div class="flex items-center gap-1 text-xs text-success font-medium mt-1">
          <ShieldCheck class="size-3" />
          <span>Auto-rotation ready</span>
        </div>
      </div>

      <!-- Avg Latency -->
      <div class="card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold text-base-content/60 uppercase">Avg Response</span>
          <div class="w-9 h-9 rounded-2xl bg-warning/10 text-warning flex items-center justify-center">
            <Clock class="size-5" />
          </div>
        </div>
        <div v-if="isLoading" class="skeleton h-8 w-16 rounded-lg mt-2"></div>
        <div v-else class="text-2xl font-black text-base-content mt-2">
          {{ formatLatency(overview.avg_latency_ms) }}
        </div>
        <div class="flex items-center gap-1 text-xs text-warning font-medium mt-1">
          <Zap class="size-3" />
          <span>Stream & batch</span>
        </div>
      </div>
    </div>

    <!-- Quick Navigation Cards to Usage & Quota -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <!-- Usage & Analytics Nav -->
      <NuxtLink
        to="/dashboard/usage"
        class="card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs hover:border-primary/50 transition-all group flex flex-col justify-between"
      >
        <div class="flex items-start justify-between">
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 rounded-2xl bg-primary/10 text-primary flex items-center justify-center group-hover:scale-105 transition-transform">
              <Activity class="size-6" />
            </div>
            <div>
              <h2 class="text-lg font-bold text-base-content">Usage & Analytics</h2>
              <p class="text-xs text-base-content/60 mt-0.5">Topologi interaktif node hub, grafik throughput hourly, & feed log real-time.</p>
            </div>
          </div>
          <ChevronRight class="size-5 text-base-content/40 group-hover:text-primary transition-colors" />
        </div>
      </NuxtLink>

      <!-- Quota Tracker Nav -->
      <NuxtLink
        to="/dashboard/quota"
        class="card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs hover:border-success/50 transition-all group flex flex-col justify-between"
      >
        <div class="flex items-start justify-between">
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 rounded-2xl bg-success/10 text-success flex items-center justify-center group-hover:scale-105 transition-transform">
              <Gauge class="size-6" />
            </div>
            <div>
              <h2 class="text-lg font-bold text-base-content">Quota Tracker</h2>
              <p class="text-xs text-base-content/60 mt-0.5">Pantau rolling window 5 jam & limit request tanpa resiko suspend upstream.</p>
            </div>
          </div>
          <ChevronRight class="size-5 text-base-content/40 group-hover:text-success transition-colors" />
        </div>
      </NuxtLink>
    </div>

    <!-- Engine Status Badges & Quick Recent Feed -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
      <!-- Engines Status -->
      <div class="lg:col-span-5 card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs space-y-3">
        <h2 class="font-bold text-base text-base-content flex items-center gap-2">
          <Server class="size-4 text-primary" />
          <span>Status Engine Terdaftar</span>
        </h2>
        <div class="space-y-2">
          <div
            v-for="eng in [
              { name: 'Antigravity (AG)', model: 'gemini-3.8-flash, pro', badge: 'Active' },
              { name: 'OpenAI Codex (CX)', model: 'gpt-6-luna, gpt-reserve', badge: 'Active' },
              { name: 'Groq LPUs', model: 'qwen3.8-27b, llama3', badge: 'Active' },
              { name: 'Kiro AWS', model: 'claude-haiku-4.5', badge: 'Active' },
            ]"
            :key="eng.name"
            class="flex items-center justify-between p-3 rounded-2xl bg-base-200/50 border border-base-300/40 text-xs"
          >
            <div>
              <span class="font-bold text-base-content block">{{ eng.name }}</span>
              <span class="text-[11px] text-base-content/50 font-mono">{{ eng.model }}</span>
            </div>
            <span class="badge badge-sm badge-success font-medium">{{ eng.badge }}</span>
          </div>
        </div>
      </div>

      <!-- Recent 5 Requests -->
      <div class="lg:col-span-7 card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs space-y-3">
        <div class="flex items-center justify-between">
          <h2 class="font-bold text-base text-base-content flex items-center gap-2">
            <Clock class="size-4 text-base-content/60" />
            <span>Aktivitas Permintaan Terakhir</span>
          </h2>
          <NuxtLink to="/dashboard/usage" class="text-xs text-primary font-semibold hover:underline">
            Lihat Semua
          </NuxtLink>
        </div>

        <div v-if="recentLogs.length === 0" class="text-center py-8 text-xs text-base-content/40">
          Belum ada riwayat request terbaru.
        </div>

        <div v-else class="space-y-2">
          <div
            v-for="(log, idx) in recentLogs"
            :key="idx"
            class="flex items-center justify-between p-2.5 rounded-2xl bg-base-200/50 border border-base-300/40 text-xs"
          >
            <div class="flex items-center gap-2">
              <span
                class="size-2 rounded-full"
                :class="log.status_code === 200 ? 'bg-success' : 'bg-error'"
              ></span>
              <span class="font-bold text-base-content font-mono">{{ log.model }}</span>
            </div>
            <div class="text-right text-[11px] text-base-content/60 font-mono">
              {{ log.tokens_in }}↑ {{ log.tokens_out }}↓ · {{ formatLatency(log.latency_ms) }}
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
