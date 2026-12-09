<script setup lang="ts">
import { ref, onMounted } from 'vue'
import {
  Terminal,
  Copy,
  Check,
  ArrowRight,
  ShieldCheck,
  RefreshCw,
  Activity,
  Cpu,
  Code2,
} from 'lucide-vue-next'

definePageMeta({
  layout: false,
})

useSeoMeta({
  title: 'Unified AI API Gateway',
  description:
    'Satukan OpenAI Codex, Claude/Kiro, Gemini/Antigravity, dan Groq di balik satu endpoint standar OpenAI dengan rotasi akun otomatis dan pemantauan kuota real-time.',
  ogTitle: 'PULSE AI Gateway — Unified AI API Gateway',
  ogDescription:
    'Satu pintu API kompatibel OpenAI untuk seluruh ekosistem model AI dengan rotasi akun otomatis dan Token Warmer.',
})

const config = useRuntimeConfig()
const apiBase = config.public.relayApiBase || config.public.apiBase

const activeTab = ref<'curl' | 'python' | 'node'>('curl')
const copiedKey = ref('')
const summary = ref<{
  status: string
  active_accounts: number
  providers: Record<string, number>
}>({
  status: 'operational',
  active_accounts: 0,
  providers: { codex: 0, kiro: 0, antigravity: 0, groq: 0, openai: 0 },
})

const scopedEndpoints = [
  {
    path: '/v1/chat/completions',
    name: 'Unified Auto-Routing',
    desc: 'Pemilihan provider & rotasi akun otomatis dalam satu endpoint.',
    tag: 'DEFAULT',
  },
  {
    path: '/cx/v1',
    name: 'OpenAI Codex',
    desc: 'Scoped endpoint khusus OpenAI Codex (OAuth PKCE).',
    tag: 'CODEX',
  },
  {
    path: '/kr/v1',
    name: 'AWS Kiro / Claude',
    desc: 'Scoped endpoint khusus Claude Haiku & Sonnet via AWS.',
    tag: 'KIRO',
  },
  {
    path: '/ag/v1',
    name: 'Antigravity / Gemini',
    desc: 'Scoped endpoint khusus Gemini 2.5 / 3.0 via Antigravity.',
    tag: 'AG',
  },
  {
    path: '/groq/v1',
    name: 'Groq & Compatible',
    desc: 'Scoped endpoint untuk Groq LPU, AISubs, dan Rinsdev.',
    tag: 'GROQ',
  },
]

const codeSnippets: Record<'curl' | 'python' | 'node', string> = {
  curl: `curl -X POST https://pulse.praktik.web.id/v1/chat/completions \\
  -H "Content-Type: application/json" \\
  -H "Authorization: Bearer YOUR_RELAY_KEY" \\
  -d '{
    "model": "gpt-5.3-codex",
    "messages": [{"role": "user", "content": "Hello PULSE!"}]
  }'`,
  python: `from openai import OpenAI

client = OpenAI(
    base_url="https://pulse.praktik.web.id/v1",
    api_key="YOUR_RELAY_KEY",
)

resp = client.chat.completions.create(
    model="claude-sonnet-4-5",
    messages=[{"role": "user", "content": "Hello PULSE!"}],
)
print(resp.choices[0].message.content)`,
  node: `import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://pulse.praktik.web.id/v1",
  apiKey: "YOUR_RELAY_KEY",
});

const resp = await client.chat.completions.create({
  model: "gemini-2.5-pro",
  messages: [{ role: "user", content: "Hello PULSE!" }],
});
console.log(resp.choices[0].message.content);`,
}

const copyText = async (key: string, text: string) => {
  try {
    await navigator.clipboard.writeText(text)
    copiedKey.value = key
    setTimeout(() => {
      if (copiedKey.value === key) copiedKey.value = ''
    }, 1800)
  } catch (_) {}
}

onMounted(async () => {
  try {
    const res = await fetch(`${apiBase}/api/public/summary`)
    if (res.ok) {
      summary.value = await res.json()
    }
  } catch (_) {}
})
</script>

<template>
  <div class="min-h-screen bg-[#090C0A] text-[#F3F4F6]">
    <!-- Sticky Top Navbar -->
    <header class="sticky top-0 z-40 border-b border-[#1E2922] bg-[#090C0A]/90 backdrop-blur-md">
      <div class="mx-auto flex max-w-6xl items-center justify-between px-4 py-3 sm:px-6">
        <a href="#overview" class="flex items-center gap-2.5">
          <img src="/logo-pulse.svg" alt="PULSE" class="h-8 w-8 rounded-lg border border-[#1E2922]" />
          <div class="flex items-center gap-2">
            <span class="font-bold tracking-tight text-[#F3F4F6]">PULSE</span>
            <span class="rounded border border-[#34D399]/20 bg-[#34D399]/10 px-1.5 py-0.5 font-mono text-[10px] text-[#34D399]">
              GATEWAY
            </span>
          </div>
        </a>

        <nav class="hidden md:flex items-center gap-6 text-xs font-medium text-[#9CA3AF]">
          <a href="#overview" class="hover:text-[#F3F4F6] transition-colors">Overview</a>
          <a href="#endpoints" class="hover:text-[#F3F4F6] transition-colors">Endpoints</a>
          <a href="#status" class="hover:text-[#F3F4F6] transition-colors">Status</a>
          <a href="#quickstart" class="hover:text-[#F3F4F6] transition-colors">Docs</a>
        </nav>

        <div class="flex items-center gap-3">
          <div class="hidden sm:flex items-center gap-1.5 rounded-md border border-[#1E2922] bg-[#111613] px-2.5 py-1 font-mono text-[10px] text-[#34D399]">
            <span class="h-1.5 w-1.5 rounded-full bg-[#34D399] animate-pulse"></span>
            GATEWAY ONLINE
          </div>
          <NuxtLink
            to="/login"
            class="relay-btn-primary inline-flex items-center gap-1.5 px-3.5 py-2 text-xs"
          >
            <span>Console Login</span>
            <ArrowRight class="h-3.5 w-3.5" />
          </NuxtLink>
        </div>
      </div>
    </header>

    <main class="mx-auto max-w-6xl px-4 sm:px-6">
      <!-- Overview / Hero -->
      <section id="overview" class="py-12 md:py-20">
        <div class="grid gap-10 lg:grid-cols-12 lg:items-center">
          <div class="lg:col-span-7 space-y-5">
            <div class="inline-flex items-center gap-2 rounded-md border border-[#1E2922] bg-[#111613] px-3 py-1 font-mono text-[11px] uppercase tracking-wider text-[#34D399]">
              ONE ENDPOINT &middot; MULTI MODELS &middot; UNIFIED GATEWAY
            </div>
            <h1 class="text-3xl sm:text-4xl lg:text-5xl font-bold tracking-tight text-[#F3F4F6] leading-tight">
              Satu Pintu API untuk Seluruh Ekosistem Model AI.
            </h1>
            <p class="max-w-xl text-sm leading-relaxed text-[#9CA3AF]">
              Satukan OpenAI Codex, Claude/Kiro, Gemini/Antigravity, dan Groq di balik satu endpoint standar OpenAI—lengkap dengan rotasi akun otomatis, Token Warmer, dan pemantauan kuota real-time.
            </p>
            <div class="flex flex-wrap items-center gap-3 pt-1">
              <a href="#quickstart" class="relay-btn-primary inline-flex items-center gap-2 px-4 py-2.5 text-xs">
                <Terminal class="h-4 w-4" />
                <span>Quickstart Guide</span>
              </a>
              <NuxtLink to="/login" class="relay-btn-ghost inline-flex items-center gap-2 px-4 py-2.5 text-xs">
                <span>Open Console</span>
                <ArrowRight class="h-3.5 w-3.5" />
              </NuxtLink>
            </div>
          </div>

          <!-- Terminal Preview -->
          <div class="lg:col-span-5">
            <div class="overflow-hidden rounded-xl border border-[#1E2922] bg-[#111613]">
              <div class="flex items-center justify-between border-b border-[#1E2922] px-4 py-2.5">
                <div class="flex items-center gap-1.5">
                  <span class="h-2.5 w-2.5 rounded-full bg-[#1E2922]"></span>
                  <span class="h-2.5 w-2.5 rounded-full bg-[#1E2922]"></span>
                  <span class="h-2.5 w-2.5 rounded-full bg-[#1E2922]"></span>
                </div>
                <span class="font-mono text-[10px] text-[#6B7280]">POST /v1/chat/completions</span>
              </div>
              <pre class="overflow-x-auto p-4 font-mono text-[11px] leading-relaxed text-[#D1D5DB]"><code>{
  "id": "pulse-9f3a1c",
  "model": "gpt-5.3-codex",
  "routed_via": "cx/codex_1",
  "status": "200 OK",
  "usage": {
    "prompt_tokens": 128,
    "completion_tokens": 412
  }
}</code></pre>
            </div>
          </div>
        </div>

        <!-- 3 Pillars -->
        <div class="mt-12 grid gap-4 md:grid-cols-3">
          <div class="relay-card p-5 space-y-2">
            <Cpu class="h-5 w-5 text-[#34D399]" />
            <h3 class="text-sm font-semibold text-[#F3F4F6]">Unified OpenAI Compatibility</h3>
            <p class="text-xs leading-relaxed text-[#9CA3AF]">
              Ganti model lintas provider cukup lewat parameter <code class="text-[#34D399]">model</code> tanpa mengubah struktur kode client.
            </p>
          </div>
          <div class="relay-card p-5 space-y-2">
            <RefreshCw class="h-5 w-5 text-[#34D399]" />
            <h3 class="text-sm font-semibold text-[#F3F4F6]">Smart Rotation &amp; Token Warmer</h3>
            <p class="text-xs leading-relaxed text-[#9CA3AF]">
              Distribusi request otomatis ke akun aktif untuk menghindari rate-limit (429), disertai refresh token di latar belakang.
            </p>
          </div>
          <div class="relay-card p-5 space-y-2">
            <ShieldCheck class="h-5 w-5 text-[#34D399]" />
            <h3 class="text-sm font-semibold text-[#F3F4F6]">Granular Telemetry &amp; Quota Guard</h3>
            <p class="text-xs leading-relaxed text-[#9CA3AF]">
              Transparansi penuh untuk token input/cached/output, estimasi biaya, dan sisa kuota upstream.
            </p>
          </div>
        </div>
      </section>

      <!-- Endpoints -->
      <section id="endpoints" class="border-t border-[#1E2922] py-12 md:py-16 space-y-6">
        <div>
          <div class="font-mono text-[11px] uppercase tracking-wider text-[#34D399]">ROUTING &amp; SCOPED ENDPOINTS</div>
          <h2 class="mt-1 text-2xl font-bold tracking-tight text-[#F3F4F6]">Satu Kontrak API, Banyak Jalur</h2>
          <p class="mt-1 text-xs text-[#9CA3AF]">Pilih endpoint terpadu atau arahkan langsung ke provider spesifik.</p>
        </div>

        <div class="grid gap-3 md:grid-cols-2">
          <div
            v-for="ep in scopedEndpoints"
            :key="ep.path"
            class="relay-card-hover flex items-start justify-between gap-3 p-4"
          >
            <div class="space-y-1 min-w-0">
              <div class="flex items-center gap-2">
                <span class="font-mono text-xs font-semibold text-[#34D399] truncate">{{ ep.path }}</span>
                <span class="rounded border border-[#1E2922] bg-[#090C0A] px-1.5 py-0.5 font-mono text-[10px] text-[#9CA3AF]">
                  {{ ep.tag }}
                </span>
              </div>
              <div class="text-xs font-medium text-[#F3F4F6]">{{ ep.name }}</div>
              <p class="text-[11px] text-[#9CA3AF]">{{ ep.desc }}</p>
            </div>
            <button
              @click="copyText(ep.path, ep.path)"
              class="shrink-0 rounded-md border border-[#1E2922] bg-[#090C0A] p-2 text-[#9CA3AF] hover:border-[#34D399]/40 hover:text-[#34D399] cursor-pointer"
              title="Copy endpoint"
            >
              <Check v-if="copiedKey === ep.path" class="h-3.5 w-3.5 text-[#34D399]" />
              <Copy v-else class="h-3.5 w-3.5" />
            </button>
          </div>
        </div>
      </section>

      <!-- Status -->
      <section id="status" class="border-t border-[#1E2922] py-12 md:py-16 space-y-6">
        <div class="flex flex-wrap items-center justify-between gap-3">
          <div>
            <div class="font-mono text-[11px] uppercase tracking-wider text-[#34D399]">LIVE GATEWAY HEALTH</div>
            <h2 class="mt-1 text-2xl font-bold tracking-tight text-[#F3F4F6]">Status Upstream &amp; Pool Akun</h2>
          </div>
          <div class="inline-flex items-center gap-2 rounded-lg border border-[#34D399]/20 bg-[#34D399]/10 px-3 py-1.5 font-mono text-xs text-[#34D399]">
            <Activity class="h-3.5 w-3.5" />
            <span>All Systems Operational &middot; {{ summary.active_accounts }} Akun Aktif</span>
          </div>
        </div>

        <div class="grid gap-3 sm:grid-cols-2 lg:grid-cols-5">
          <div
            v-for="(count, name) in summary.providers"
            :key="name"
            class="relay-card p-4 space-y-1.5"
          >
            <div class="flex items-center justify-between">
              <span class="font-mono text-xs uppercase text-[#9CA3AF]">{{ name }}</span>
              <span class="h-2 w-2 rounded-full" :class="count > 0 ? 'bg-[#34D399]' : 'bg-[#6B7280]'"></span>
            </div>
            <div class="font-mono text-xl font-bold text-[#F3F4F6] tabular-nums">{{ count }}</div>
            <div class="text-[11px] text-[#6B7280]">Akun siap melayani</div>
          </div>
        </div>
      </section>

      <!-- Quickstart Docs -->
      <section id="quickstart" class="border-t border-[#1E2922] py-12 md:py-16 space-y-6">
        <div>
          <div class="font-mono text-[11px] uppercase tracking-wider text-[#34D399]">DEVELOPER QUICKSTART</div>
          <h2 class="mt-1 text-2xl font-bold tracking-tight text-[#F3F4F6]">Integrasi dalam Hitungan Detik</h2>
          <p class="mt-1 text-xs text-[#9CA3AF]">Gunakan SDK OpenAI standar atau hubungkan langsung ke Cline, Roo Code, dan Continue.dev.</p>
        </div>

        <div class="overflow-hidden rounded-xl border border-[#1E2922] bg-[#111613]">
          <div class="flex items-center justify-between border-b border-[#1E2922] px-4 py-2">
            <div class="flex items-center gap-1">
              <button
                v-for="tab in (['curl', 'python', 'node'] as const)"
                :key="tab"
                @click="activeTab = tab"
                class="rounded-md px-3 py-1.5 font-mono text-xs transition-colors cursor-pointer"
                :class="activeTab === tab ? 'bg-[#34D399]/10 text-[#34D399] border border-[#34D399]/20' : 'text-[#9CA3AF] hover:text-[#F3F4F6]'"
              >
                {{ tab === 'curl' ? 'cURL' : tab === 'python' ? 'Python' : 'Node.js' }}
              </button>
            </div>
            <button
              @click="copyText('snippet', codeSnippets[activeTab])"
              class="inline-flex items-center gap-1.5 rounded-md border border-[#1E2922] bg-[#090C0A] px-2.5 py-1 font-mono text-[11px] text-[#9CA3AF] hover:text-[#F3F4F6] cursor-pointer"
            >
              <Check v-if="copiedKey === 'snippet'" class="h-3.5 w-3.5 text-[#34D399]" />
              <Copy v-else class="h-3.5 w-3.5" />
              <span>{{ copiedKey === 'snippet' ? 'Copied' : 'Copy' }}</span>
            </button>
          </div>
          <pre class="overflow-x-auto p-4 font-mono text-xs leading-relaxed text-[#D1D5DB]"><code>{{ codeSnippets[activeTab] }}</code></pre>
        </div>

        <div class="relay-card flex flex-col sm:flex-row sm:items-center justify-between gap-4 p-4">
          <div class="flex items-start gap-3">
            <Code2 class="mt-0.5 h-5 w-5 shrink-0 text-[#34D399]" />
            <div>
              <div class="text-xs font-semibold text-[#F3F4F6]">AI Coding Assistants (Cline / Roo Code / Continue.dev)</div>
              <p class="mt-0.5 text-[11px] text-[#9CA3AF]">
                Pilih provider <strong class="text-[#F3F4F6]">OpenAI Compatible</strong>, lalu isi Base URL dengan
                <code class="text-[#34D399]">https://pulse.praktik.web.id/v1</code>.
              </p>
            </div>
          </div>
          <NuxtLink to="/login" class="relay-btn-ghost shrink-0 px-3.5 py-2 text-xs text-center">
            Kelola Akun &rarr;
          </NuxtLink>
        </div>
      </section>
    </main>

    <!-- Footer -->
    <footer class="border-t border-[#1E2922] py-8">
      <div class="mx-auto flex max-w-6xl flex-col sm:flex-row items-start sm:items-center justify-between gap-4 px-4 sm:px-6 text-xs text-[#6B7280]">
        <div class="flex items-center gap-2.5">
          <img src="/logo-pulse.svg" alt="PULSE" class="h-6 w-6 rounded border border-[#1E2922]" />
          <span>PULSE AI Gateway &mdash; Unified AI API Gateway &amp; Multi-Account Relay</span>
        </div>
        <div class="flex items-center gap-5">
          <a href="#overview" class="hover:text-[#F3F4F6]">Overview</a>
          <a href="#endpoints" class="hover:text-[#F3F4F6]">Endpoints</a>
          <a href="#status" class="hover:text-[#F3F4F6]">Status</a>
          <a href="#quickstart" class="hover:text-[#F3F4F6]">Quickstart</a>
          <NuxtLink to="/login" class="text-[#34D399] hover:underline">Admin Sign In</NuxtLink>
        </div>
      </div>
    </footer>
  </div>
</template>
