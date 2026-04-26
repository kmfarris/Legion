<template>
  <section>
    <h2>Command Theater</h2>
    <p class="subtle">Live mission and agent posture overview.</p>
    <div class="grid">
      <StatCard label="Active Agents" :value="store.activeAgents" />
      <StatCard label="Pending Approvals" :value="store.pendingApprovals" />
      <StatCard label="Risk Alerts" :value="store.riskAlerts" />
    </div>
  </section>
</template>

<script setup lang="ts">
import StatCard from "../components/StatCard.vue";
import { useCockpitStore } from "../stores/useCockpitStore";

const store = useCockpitStore();
</script>
