<template>
  <section>
    <h2>{{ isEdit ? "Edit Bookmark" : "New Bookmark" }}</h2>
    <form @submit.prevent="submit">
      <div>
        <label>Title</label>
        <input v-model="form.title" required />
      </div>
      <div>
        <label>URL</label>
        <input v-model="form.url" type="url" required />
      </div>
      <div>
        <label>Description</label>
        <textarea v-model="form.description" rows="3" />
      </div>
      <div>
        <label>Tags (comma-separated)</label>
        <input v-model="form.tags" />
      </div>
      <button type="submit" :disabled="loading">
        {{ isEdit ? "Update" : "Create" }}
      </button>
      <p v-if="error" class="error">{{ error }}</p>
    </form>
  </section>
</template>

<script setup>
import { onMounted, ref, computed } from "vue";
import { useRoute, useRouter } from "vue-router";
import api from "../api/http";

const route = useRoute();
const router = useRouter();

const form = ref({
  title: "",
  url: "",
  description: "",
  tags: "",
});
const loading = ref(false);
const error = ref("");

const isEdit = computed(() => !!route.params.id);

async function loadBookmark() {
  if (!isEdit.value) return;
  loading.value = true;
  try {
    const resp = await api.get(`/api/bookmarks/${route.params.id}`);
    const b = resp.data;
    form.value.title = b.title;
    form.value.url = b.url;
    form.value.description = b.description || "";
    form.value.tags = b.tags || "";
  } catch (e) {
    error.value = "Failed to load bookmark";
  } finally {
    loading.value = false;
  }
}

async function submit() {
  loading.value = true;
  error.value = "";
  try {
    if (isEdit.value) {
      await api.put(`/api/bookmarks/${route.params.id}`, form.value);
    } else {
      await api.post("/api/bookmarks", form.value);
    }
    router.push({ name: "bookmarks" });
  } catch (e) {
    error.value = "Failed to save bookmark";
  } finally {
    loading.value = false;
  }
}

onMounted(loadBookmark);
</script>

<style scoped>
.error {
  color: red;
}
</style>
