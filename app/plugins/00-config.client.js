export default defineNuxtPlugin(async () => {
  if (import.meta.server) return

  const config = useRuntimeConfig()
  try {
    const res = await fetch('/config.json', { cache: 'no-store' })
    if (!res.ok) return
    const overrides = await res.json()
    if (overrides && typeof overrides === 'object') {
      Object.assign(config.public, overrides)
    }
  } catch {
    // Fallback ke runtimeConfig bawaan jika /config.json tidak tersedia
  }
})
