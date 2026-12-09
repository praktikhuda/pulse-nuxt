export default defineNuxtRouteMiddleware(async (to) => {
  const isDashboard = to.path.startsWith('/dashboard');
  const isLogin = to.path === '/login';

  if (!isDashboard && !isLogin) {
    return;
  }

  const headers = import.meta.server ? useRequestHeaders(['cookie']) : {};

  let isAuthenticated = false;
  try {
    const res = await $fetch('/api/admin/me', {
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
