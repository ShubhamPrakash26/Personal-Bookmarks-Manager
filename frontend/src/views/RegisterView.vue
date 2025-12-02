<template>
  <section>
    <h2>Register</h2>
    <form @submit.prevent="submit">
      <div>
        <label>Email</label>
        <input v-model="email" type="email" required />
      </div>
      <div>
        <label>Password</label>
        <input v-model="password" type="password" required />
      </div>
      <div>
        <label>Confirm Password</label>
        <input v-model="passwordConfirm" type="password" required />
      </div>
      <button type="submit" :disabled="loading">Register</button>
      <p v-if="error" class="error">{{ error }}</p>
      <p v-if="success" class="success">
        Registration successful. You can log in now.
      </p>
    </form>
  </section>
</template>

<script setup>
import { ref } from "vue";
import api from "../api/http";

const email = ref("");
const password = ref("");
const passwordConfirm = ref("");
const loading = ref(false);
const error = ref("");
const success = ref(false);

async function submit() {
  error.value = "";
  success.value = false;
  if (password.value !== passwordConfirm.value) {
    error.value = "Passwords do not match";
    return;
  }
  loading.value = true;
  try {
    await api.post("/register", {
      email: email.value,
      password: password.value,
    });
    success.value = true;
  } catch (e) {
    error.value = "Registration failed";
  } finally {
    loading.value = false;
  }
}
</script>

<style scoped>
.error {
  color: red;
}
.success {
  color: green;
}
</style>
