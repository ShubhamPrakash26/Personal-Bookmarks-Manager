<template>
  <nav class="nav">
    <div class="nav-left">
      <span class="brand">Bookmarks</span>
    </div>
    <div class="nav-right">
      <RouterLink v-if="!isLoggedIn" to="/login">Login</RouterLink>
      <RouterLink v-if="!isLoggedIn" to="/register">Register</RouterLink>
      <RouterLink v-if="isLoggedIn" to="/bookmarks">My Bookmarks</RouterLink>
      <button v-if="isLoggedIn" @click="logout">Logout</button>
    </div>
  </nav>
</template>

<script setup>
import { computed } from "vue";
import { useRouter, RouterLink } from "vue-router";

const router = useRouter();
const isLoggedIn = computed(() => !!localStorage.getItem("authToken"));

function logout() {
  localStorage.removeItem("authToken");
  router.push({ name: "login" });
}
</script>

<style scoped>
.nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 1rem;
  background: #222;
  color: #fff;
}
.nav-right a,
.nav-right button {
  margin-left: 0.75rem;
  color: #fff;
  text-decoration: none;
  background: transparent;
  border: none;
  cursor: pointer;
}
.brand {
  font-weight: 600;
}
</style>
