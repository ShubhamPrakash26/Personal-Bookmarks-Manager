<template>
  <section>
    <header class="header">
      <h2>My Bookmarks</h2>
      <RouterLink class="btn" :to="{ name: 'bookmark-new' }">
        New Bookmark
      </RouterLink>
    </header>

    <p v-if="loading">Loading...</p>
    <p v-if="error" class="error">{{ error }}</p>

    <table v-if="bookmarks.length">
      <thead>
        <tr>
          <th>Title</th>
          <th>URL</th>
          <th>Tags</th>
          <th></th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="b in bookmarks" :key="b.id">
          <td>{{ b.title }}</td>
          <td>
            <a :href="b.url" target="_blank" rel="noopener noreferrer">
              {{ b.url }}
            </a>
          </td>
          <td>{{ b.tags }}</td>
          <td>
            <RouterLink
              :to="{ name: 'bookmark-edit', params: { id: b.id } }"
            >
              Edit
            </RouterLink>
            <button @click="remove(b.id)">Delete</button>
          </td>
        </tr>
      </tbody>
    </table>

    <p v-if="!loading && !bookmarks.length">No bookmarks yet.</p>
  </section>
</template>

<script setup>
import { onMounted, ref } from "vue";
import { RouterLink } from "vue-router";
import api from "../api/http";

const bookmarks = ref([]);
const loading = ref(false);
const error = ref("");

async function load() {
  loading.value = true;
  error.value = "";
  try {
    const resp = await api.get("/api/bookmarks");
    bookmarks.value = resp.data.items || [];
  } catch (e) {
    error.value = "Failed to load bookmarks";
  } finally {
    loading.value = false;
  }
}

async function remove(id) {
  if (!confirm("Delete this bookmark?")) return;
  try {
    await api.delete(`/api/bookmarks/${id}`);
    bookmarks.value = bookmarks.value.filter((b) => b.id !== id);
  } catch (e) {
    alert("Failed to delete");
  }
}

onMounted(load);
</script>

<style scoped>
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.btn {
  padding: 0.25rem 0.5rem;
  border: 1px solid #333;
  border-radius: 4px;
  text-decoration: none;
}
.error {
  color: red;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 1rem;
}
th,
td {
  border: 1px solid #ddd;
  padding: 0.5rem;
}
</style>
