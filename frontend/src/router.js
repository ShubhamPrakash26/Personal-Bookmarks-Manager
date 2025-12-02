import { createRouter, createWebHistory } from "vue-router";
import LoginView from "./views/LoginView.vue";
import RegisterView from "./views/RegisterView.vue";
import BookmarksListView from "./views/BookmarksListView.vue";
import BookmarkFormView from "./views/BookmarkFormView.vue";

const routes = [
  { path: "/login", name: "login", component: LoginView },
  { path: "/register", name: "register", component: RegisterView },
  {
    path: "/bookmarks",
    name: "bookmarks",
    component: BookmarksListView,
    meta: { requiresAuth: true },
  },
  {
    path: "/bookmarks/new",
    name: "bookmark-new",
    component: BookmarkFormView,
    meta: { requiresAuth: true },
  },
  {
    path: "/bookmarks/:id/edit",
    name: "bookmark-edit",
    component: BookmarkFormView,
    meta: { requiresAuth: true },
    props: true,
  },
  { path: "/:pathMatch(.*)*", redirect: "/bookmarks" },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to, from, next) => {
  const isLoggedIn = !!localStorage.getItem("authToken");
  if (to.meta.requiresAuth && !isLoggedIn) {
    next({ name: "login" });
  } else if ((to.name === "login" || to.name === "register") && isLoggedIn) {
    next({ name: "bookmarks" });
  } else {
    next();
  }
});

export default router;
