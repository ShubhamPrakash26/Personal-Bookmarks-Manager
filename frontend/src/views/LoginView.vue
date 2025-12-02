<template>
  <section>
    <h2>Login</h2>
    <form @submit.prevent="submit">
      <div>
        <label>Email</label>
        <input v-model="email" type="email" required />
      </div>
      <div>
        <label>Password</label>
        <input v-model="password" type="password" required />
      </div>
      <button type="submit" :disabled="loading">Login</button>
      <p v-if="error" class="error">{{ error }}</p>
    </form>
  </section>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../api/http";

const email = ref("");
const password = ref("");
const loading = ref(false);
const error = ref("");
const router = useRouter();

async function submit() {
  error.value = "";
  loading.value = true;
  try {
    const resp = await api.post("/login?include_auth_token", {
      email: email.value,
      password: password.value,
    });
    const token =
      resp.data?.response?.user?.authentication_token ||
      resp.data?.user?.authentication_token;
    if (!token) {
      throw new Error("No auth token returned");
    }
    localStorage.setItem("authToken", token);
    router.push({ name: "bookmarks" });
  } catch (e) {
    error.value = "Invalid credentials or server error";
  } finally {
    loading.value = false;
  }
}
</script>

<style scoped>
.error {
  color: red;
  margin-top: 0.5rem;
}
</style>
