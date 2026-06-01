<script setup>
import { RouterLink, RouterView, useRouter } from 'vue-router'
import axios from 'axios'
import {ref} from 'vue'
import { useCounterStore } from './stores/counter'
import { storeToRefs } from 'pinia'

const store = useCounterStore()
const {isLoading, todoTotalLength} = storeToRefs(store)


const componentKey = ref(0) // On crée une clé numérique
</script>

<template>
  <div class="app-container">
    <header class="main-header">
      <div class="container">
        <h1>Ma TodoApp</h1>
        <div class="stats-badge" v-if="!isLoading">
          Total: {{ todoTotalLength }}
        </div>
      </div>
    </header>
    <main class="main-content">
      <div class="container">
        <!-- Loader global si besoin -->
        <div v-if="isLoading" class="loader">Chargement des données...</div>
        
        <!-- C'est ici que s'afficheront tes pages (Home, Details, etc.) -->
        <RouterView :key="componentKey" />
      </div>
    </main>
  </div>

</template>

<style scoped>

/* 1. Layout de base */
.container {
  max-width: 800px;
  margin: 0 auto;
  padding: 0 20px;
}

.app-container {
  font-family: sans-serif;
  color: #2c3e50;
}

/* 2. Header & Stats */
.main-header {
  background-color: #f8f9fa;
  padding: 20px 0;
  border-bottom: 1px solid #ddd;
  text-align: center;
}

.stats-badge {
  display: inline-block;
  background-color: #42b983; /* Vert Vue */
  color: white;
  padding: 5px 15px;
  border-radius: 20px;
  font-weight: bold;
  font-size: 0.9rem;
}
.loader {
  text-align: center;
  padding: 20px;
  color: #666;
}
</style>


