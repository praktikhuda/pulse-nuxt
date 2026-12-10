<script setup>
// titleTemplate harus di app.vue (bukan nuxt.config): fungsi di nuxt.config
// tidak ikut ke runtime/prerender sehingga suffix brand hilang.
useHead({
  titleTemplate: (t) => (!t || t.includes("PULSE") ? t : `${t} · PULSE AI Gateway`),
});
</script>

<template>
  <div>
    <NuxtLayout>
      <NuxtPage />
    </NuxtLayout>
    <ToastNotification />
    <ConfirmModal />
  </div>
</template>
