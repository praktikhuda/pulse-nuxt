<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue';
import {
  Activity,
  RefreshCw,
  Clock,
  ArrowUp,
  ArrowDown,
  Layers,
  Zap,
  Sparkles,
  ShieldCheck,
  CheckCircle2,
  AlertTriangle,
  Server,
  Cpu,
  BarChart3
} from 'lucide-vue-next';
import { useRelayApi } from '~/composables/useRelayApi';

useHead({
  title: 'Usage & Analytics',
});

const relayApi = useRelayApi();

const state = ref('loading');
const isRefreshing = ref(false);
const autoRefresh = ref(true);
let timer = null;

const timeRange = ref('24h');
const activeChartTab = ref('tokens'); // 'tokens' | 'requests'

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
const usageSeries = ref([]);

const fetchData = async (silent = false) => {
  if (!silent) isRefreshing.value = true;
  try {
    const hours = timeRange.value === 'today' ? 12 : timeRange.value === '7D' ? 168 : 24;
    const [overviewData, recentData, usageData] = await Promise.all([
      relayApi.getOverview(),
      relayApi.getRecentLogs(30),
      relayApi.getUsage(hours),
    ]);

    overview.value = overviewData;
    recentLogs.value = recentData.logs || [];
    usageSeries.value = usageData.time_series || [];
    state.value = 'ready';
  } catch (err) {
    if (state.value !== 'ready') {
      state.value = 'error';
    }
  } finally {
    isRefreshing.value = false;
  }
};

const formatNumber = (num) => {
  return new Intl.NumberFormat('id-ID').format(num || 0);
};

const formatLatency = (ms) => {
  if (!ms || ms === 0) return '0ms';
  if (ms >= 1000) {
    return `${(ms / 1000).toFixed(2)}s`;
  }
  return `${ms}ms`;
};

const formatTimeAgo = (isoString) => {
  if (!isoString) return '-';
  const diffSec = Math.floor((new Date() - new Date(isoString)) / 1000);
  if (diffSec < 60) return `${Math.max(1, diffSec)}d lalu`;
  const diffMin = Math.floor(diffSec / 60);
  if (diffMin < 60) return `${diffMin}m lalu`;
  const diffHr = Math.floor(diffMin / 60);
  if (diffHr < 24) return `${diffHr}j lalu`;
  return `${Math.floor(diffHr / 24)}h lalu`;
};

const maxChartValue = computed(() => {
  if (usageSeries.value.length === 0) return 100;
  if (activeChartTab.value === 'tokens') {
    const maxTokens = Math.max(...usageSeries.value.map(p => (p.input_tokens + p.output_tokens)));
    return maxTokens > 0 ? maxTokens : 100;
  }
  const maxReq = Math.max(...usageSeries.value.map(p => p.requests));
  return maxReq > 0 ? maxReq : 10;
});

onMounted(() => {
  fetchData();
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
          <Activity class="size-7 text-primary" />
          <span>Usage & Analytics</span>
        </h1>
        <p class="text-xs sm:text-sm text-base-content/60 mt-1">
          Pantau volume request API, konsumsi token real-time, topologi node proxy, dan riwayat request.
        </p>
      </div>

      <div class="flex items-center gap-2 flex-wrap">
        <!-- Time Range Selector -->
        <div class="join bg-base-100 border border-base-300 rounded-xl p-0.5">
          <button
            v-for="r in ['today', '24h', '7D', '30D', 'All']"
            :key="r"
            @click="timeRange = r; fetchData(false);"
            class="join-item btn btn-xs rounded-lg uppercase"
            :class="timeRange === r ? 'btn-primary' : 'btn-ghost'"
          >
            {{ r }}
          </button>
        </div>

        <button
          @click="fetchData(false)"
          class="btn btn-ghost btn-sm rounded-xl border border-base-300 gap-1.5"
          :disabled="isRefreshing"
        >
          <RefreshCw class="size-3.5" :class="{ 'animate-spin': isRefreshing }" />
          <span>Refresh</span>
        </button>
      </div>
    </div>

    <!-- 5 Top Metric Cards -->
    <div class="grid grid-cols-2 lg:grid-cols-5 gap-3">
      <!-- Total Requests -->
      <div class="card bg-base-100 border border-base-300/80 p-4 rounded-3xl shadow-xs">
        <span class="text-[11px] font-bold text-base-content/50 uppercase tracking-wider">Total Requests</span>
        <div class="text-2xl font-black text-base-content mt-1">
          {{ formatNumber(overview.total_requests) }}
        </div>
        <div class="flex items-center gap-1 text-[11px] text-success mt-1">
          <CheckCircle2 class="size-3" />
          <span>{{ overview.success_rate.toFixed(1) }}% sukses</span>
        </div>
      </div>

      <!-- Input Tokens -->
      <div class="card bg-base-100 border border-base-300/80 p-4 rounded-3xl shadow-xs">
        <span class="text-[11px] font-bold text-base-content/50 uppercase tracking-wider">Input Tokens</span>
        <div class="text-2xl font-black text-base-content mt-1">
          {{ formatNumber(overview.total_input_tokens) }}
        </div>
        <div class="flex items-center gap-1 text-[11px] text-base-content/60 mt-1">
          <ArrowUp class="size-3 text-info" />
          <span>Prompt tokens</span>
        </div>
      </div>

      <!-- Cached Tokens -->
      <div class="card bg-base-100 border border-base-300/80 p-4 rounded-3xl shadow-xs">
        <span class="text-[11px] font-bold text-base-content/50 uppercase tracking-wider">Cached Tokens</span>
        <div class="text-2xl font-black text-primary mt-1">
          {{ formatNumber(overview.total_cached_tokens) }}
        </div>
        <div class="flex items-center gap-1 text-[11px] text-primary/70 mt-1">
          <Zap class="size-3" />
          <span>Context cache hits</span>
        </div>
      </div>

      <!-- Output Tokens -->
      <div class="card bg-base-100 border border-base-300/80 p-4 rounded-3xl shadow-xs">
        <span class="text-[11px] font-bold text-base-content/50 uppercase tracking-wider">Output Tokens</span>
        <div class="text-2xl font-black text-base-content mt-1">
          {{ formatNumber(overview.total_output_tokens) }}
        </div>
        <div class="flex items-center gap-1 text-[11px] text-base-content/60 mt-1">
          <ArrowDown class="size-3 text-success" />
          <span>Completion tokens</span>
        </div>
      </div>

      <!-- Est. Cost -->
      <div class="card bg-base-100 border border-base-300/80 p-4 rounded-3xl shadow-xs col-span-2 lg:col-span-1">
        <span class="text-[11px] font-bold text-base-content/50 uppercase tracking-wider">Est. Cost</span>
        <div class="text-2xl font-black text-success mt-1">
          ~$0.00
        </div>
        <div class="text-[11px] text-base-content/50 mt-1">
          Hemat via AI Relay Token
        </div>
      </div>
    </div>

    <!-- Central Section: Node Topology & Recent Requests Feed -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
      <!-- Recent Requests Feed -->
      <div class="lg:col-span-12 card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs flex flex-col">
        <div class="flex items-center justify-between mb-3">
          <h2 class="font-bold text-base text-base-content flex items-center gap-2">
            <Clock class="size-4 text-base-content/60" />
            <span>Recent Requests</span>
          </h2>
          <span class="badge badge-xs badge-ghost font-mono">Live Logs</span>
        </div>

        <!-- Scrollable Feed -->
        <div class="flex-1 overflow-y-auto max-h-[350px] space-y-2 pr-1">
          <div v-if="recentLogs.length === 0" class="text-center py-12 text-base-content/40 text-xs">
            Belum ada aktivitas request yang tercatat.
          </div>

          <div
            v-for="(log, idx) in recentLogs"
            :key="idx"
            class="p-2.5 rounded-2xl bg-base-200/60 hover:bg-base-200 transition-all border border-base-300/40 text-xs flex items-center justify-between gap-2"
          >
            <div class="min-w-0">
              <div class="flex items-center gap-1.5">
                <span
                  class="size-2 rounded-full shrink-0"
                  :class="log.status_code === 200 ? 'bg-success' : log.status_code === 429 ? 'bg-warning' : 'bg-error'"
                ></span>
                <span class="font-bold text-base-content truncate">{{ log.model }}</span>
              </div>
              <div class="text-[11px] text-base-content/50 font-mono mt-0.5 truncate">
                {{ log.provider }} · {{ log.client_ip }}
              </div>
            </div>

            <div class="text-right shrink-0">
              <div class="font-mono font-semibold text-base-content text-[11px]">
                <span class="text-info">{{ formatNumber(log.tokens_in) }}↑</span>
                <span class="text-success ml-1">{{ formatNumber(log.tokens_out) }}↓</span>
              </div>
              <div class="text-[10px] text-base-content/40 mt-0.5">
                {{ formatLatency(log.latency_ms) }} · {{ formatTimeAgo(log.timestamp) }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Bottom Chart: Time Series -->
    <div class="card bg-base-100 border border-base-300/80 p-5 rounded-3xl shadow-xs space-y-4">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div class="flex items-center gap-2">
          <BarChart3 class="size-5 text-primary" />
          <h2 class="font-bold text-base text-base-content">Grafik Aktivitas Hourly</h2>
        </div>

        <div class="join bg-base-200 rounded-xl p-0.5 self-start sm:self-auto">
          <button
            @click="activeChartTab = 'tokens'"
            class="join-item btn btn-xs rounded-lg"
            :class="activeChartTab === 'tokens' ? 'btn-primary' : 'btn-ghost'"
          >
            Tokens
          </button>
          <button
            @click="activeChartTab = 'requests'"
            class="join-item btn btn-xs rounded-lg"
            :class="activeChartTab === 'requests' ? 'btn-primary' : 'btn-ghost'"
          >
            Requests
          </button>
        </div>
      </div>

      <!-- Simple Responsive SVG Bar Chart -->
      <div v-if="usageSeries.length > 0" class="h-44 w-full flex items-end gap-1.5 pt-6 pb-2 px-1">
        <div
          v-for="(point, idx) in usageSeries"
          :key="idx"
          class="flex-1 flex flex-col items-center h-full justify-end group relative"
        >
          <!-- Tooltip on hover -->
          <div class="opacity-0 group-hover:opacity-100 pointer-events-none absolute -top-8 bg-neutral text-neutral-content text-[10px] rounded px-1.5 py-0.5 whitespace-nowrap z-30 transition-all font-mono">
            {{ point.time }}: {{ activeChartTab === 'tokens' ? formatNumber(point.input_tokens + point.output_tokens) + ' toks' : point.requests + ' req' }}
          </div>

          <!-- Bar fill -->
          <div
            class="w-full rounded-t-md transition-all duration-300 group-hover:brightness-110"
            :class="activeChartTab === 'tokens' ? 'bg-primary' : 'bg-info'"
            :style="{
              height: `${Math.max(6, Math.round(((activeChartTab === 'tokens' ? (point.input_tokens + point.output_tokens) : point.requests) / maxChartValue) * 100))}%`
            }"
          ></div>
          <span class="text-[9px] text-base-content/40 mt-1 font-mono truncate w-full text-center">
            {{ point.time }}
          </span>
        </div>
      </div>
      <div v-else class="text-center py-10 text-xs text-base-content/40">
        Menunggu data historis dari trafik request.
      </div>
    </div>
  </div>
</template>
