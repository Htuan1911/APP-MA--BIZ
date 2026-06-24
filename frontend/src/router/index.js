import { createRouter, createWebHistory } from "vue-router";

import AdminLayout from "../layouts/AdminLayout.vue";

import Dashboard from "../views/dashboard/Dashboard.vue";
import ContactList from "../views/contacts/ContactList.vue";
import ContactCreate from "../views/contacts/ContactCreate.vue";
import ContactDetail from "../views/contacts/ContactDetail.vue";
import ContactEdit from "../views/contacts/ContactEdit.vue";
import ContactDashboard from "../views/contacts/ContactDashboard.vue";

const routes = [
  {
    path: "/",
    component: AdminLayout,

    children: [
      {
        path: "",
        redirect: "/dashboard",
      },

      {
        path: "dashboard",
        component: Dashboard,
      },

      {
        path: "contacts",
        component: ContactDashboard,
      },

      {
        path: "contacts/list",
        component: ContactList,
      },

      {
        path: "contacts/edit/:id",
        component: ContactEdit,
      },

      {
        path: "contacts/create",
        component: ContactCreate,
      },

      {
        path: "contacts/:id",
        component: ContactDetail,
      },
    ],
  },
];

export default createRouter({
  history: createWebHistory(),
  routes,
});