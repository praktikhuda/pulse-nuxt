export default defineNuxtRouteMiddleware(async (to) => {
  // PITFALL SSG: saat `nuxt generate`, middleware global berjalan tanpa cookie
  // server-side. Tanpa guard ini, /dashboard di-prerender menjadi stub
  // <meta http-equiv="refresh" content="0; url=/login"> sehingga refresh
  // di /dashboard mendarat di /login dan layout dashboard hilang.
  // Autentikasi tetap ditegakkan client-side setelah hidrasi.
  if (import.meta.prerender) return;

  const isDashboard = to.path.startsWith('/dashboard');
  const isLogin = to.path === '/login';

  if (!isDashboard && !isLogin) {
    return;
  }

  const headers = import.meta.server ? useRequestHeaders(['cookie']) : {};
  const config = useRuntimeConfig();
  const apiBase = config.public.relayApiBase || config.public.apiBase;

  let isAuthenticated = false;
  try {
    const res = await $fetch(`${apiBase}/api/admin/me`, {
      credentials: 'include',
      headers,
    });
    isAuthenticated = Boolean(res?.authenticated);
  } catch (_) {
    isAuthenticated = false;
  }

  if (isDashboard && !isAuthenticated) {
    return navigateTo('/login', { replace: true });
  }

  if (isLogin && isAuthenticated) {
    return navigateTo('/dashboard', { replace: true });
  }
});
