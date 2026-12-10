// https://nuxt.com/docs/api/configuration/nuxt-config
import tailwindcss from "@tailwindcss/vite";

export default defineNuxtConfig({
  devServer: {
    port: 3001,
    host: '0.0.0.0',
  },
  runtimeConfig: {
    public: {
      authMode: process.env.NUXT_PUBLIC_AUTH_MODE || "standalone",
      apiBase: process.env.NUXT_PUBLIC_API_BASE || "http://127.0.0.1:8453",
      relayApiBase: process.env.NUXT_PUBLIC_RELAY_API_BASE || "http://127.0.0.1:3000",
      ssoLoginUrl: process.env.NUXT_PUBLIC_SSO_LOGIN_URL || "http://localhost:3000",
      appUrl: process.env.NUXT_PUBLIC_APP_URL || "http://localhost:3001",
    },
  },
  app: {
    head: {
      // titleTemplate ada di app/app.vue (fungsi di sini tidak ikut prerender).
      title: "PULSE AI Gateway",
      htmlAttrs: {
        lang: "id",
        "data-theme": "night",
      },
      meta: [
        { charset: "utf-8" },
        { name: "viewport", content: "width=device-width, initial-scale=1" },
        {
          name: "description",
          content:
          "PULSE AI Gateway — Unified AI API Gateway & Multi-Account Relay untuk OpenAI Codex, Claude/Kiro, Gemini/Antigravity, dan Groq dalam satu endpoint.",
        },
        {
          name: "keywords",
          content:
          "PULSE AI Gateway, AI Relay, OpenAI Compatible, Multi-Account Relay, LLM Gateway, Codex, Claude, Gemini, Groq",
        },
        { name: "author", content: "PULSE" },
        { name: "theme-color", content: "#34D399" },
        {
          property: "og:title",
          content: "PULSE AI Gateway — Unified AI API Gateway",
        },
        {
          property: "og:description",
          content:
          "Satu pintu API kompatibel OpenAI untuk seluruh ekosistem model AI dengan rotasi akun otomatis, Token Warmer, dan pemantauan kuota real-time.",
        },
        { property: "og:image", content: "/logo-pulse.svg" },
        { property: "og:type", content: "website" },
      ],
      link: [
        { rel: "icon", type: "image/x-icon", href: "/favicon.ico?v=2" },
      ],
    },
  },
  compatibilityDate: "2025-07-15",
  routeRules: {
    "/api/admin/**": { proxy: "http://127.0.0.1:3000/api/admin/**" },
  },
  devtools: { enabled: true },
  vite: {
    plugins: [tailwindcss()],
  },
  css: ["~/assets/css/main.css"],
});