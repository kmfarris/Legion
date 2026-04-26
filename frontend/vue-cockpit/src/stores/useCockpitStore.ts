import { defineStore } from "pinia";

export const useCockpitStore = defineStore("cockpit", {
  state: () => ({
    activeAgents: 7,
    pendingApprovals: 3,
    riskAlerts: 1,
  }),
});
