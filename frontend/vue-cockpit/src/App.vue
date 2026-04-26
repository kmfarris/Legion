<template>
  <div class="app-shell">
    <aside class="sidebar">
      <h1>LEGION</h1>
      <p>Master Control Cockpit</p>
      <nav>
        <RouterLink to="/">Command Theater</RouterLink>
        <RouterLink to="/approvals">Approvals</RouterLink>
        <RouterLink to="/forensics">Forensics</RouterLink>
      </nav>
    </aside>
    <main class="content">
      <RouterView />
    </main>
  </div>
</template>

<script setup lang="ts"></script>
