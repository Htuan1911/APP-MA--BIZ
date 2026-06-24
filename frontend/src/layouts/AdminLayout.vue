<script setup>
import Sidebar from '../components/common/Sidebar.vue'
</script>

<template>
  <div class="layout">

    <Sidebar />

    <div class="main">

      <!-- Header -->
      <!-- Breadcrumb -->
      <!-- Content -->

      <router-view />

    </div>

  </div>
</template>

<style scoped>
.layout{
  display:flex;
  min-height:100vh;
}

.main{
  flex:1;
  background:#f5f7fa;
}
</style>