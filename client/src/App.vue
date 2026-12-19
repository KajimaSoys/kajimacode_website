<script setup>
import {RouterLink, RouterView} from 'vue-router'
import CookieBanner from "@/components/CookieBanner.vue";
</script>

<template>
  <RouterView/>
  <CookieBanner/>
</template>

<style>

body, html {
  margin: 0;
}

/* containing block for the CanvasNest background, so it spans the page content */
#app {
  position: relative;
}

</style>
