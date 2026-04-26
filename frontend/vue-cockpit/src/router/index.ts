import { createRouter, createWebHistory } from "vue-router";

import ApprovalsView from "../views/ApprovalsView.vue";
import CommandTheaterView from "../views/CommandTheaterView.vue";
import ForensicsView from "../views/ForensicsView.vue";

const routes = [
  { path: "/", component: CommandTheaterView },
  { path: "/approvals", component: ApprovalsView },
  { path: "/forensics", component: ForensicsView },
];

export default createRouter({
  history: createWebHistory(),
  routes,
});
