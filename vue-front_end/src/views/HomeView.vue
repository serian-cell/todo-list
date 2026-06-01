<script setup>
import { useCounterStore } from '@/stores/counter'
import axios from 'axios'
import { storeToRefs } from 'pinia'
import {ref, onMounted} from 'vue'


const store = useCounterStore()
const {deleteList, initializeStore, addTodoList} = store
const {todolist, isLoading, hasPrev, hasNext, currentPage, totalCount} = storeToRefs(store)

const todo = ref('')
async function postlist(){
  if (!todo.value) return // si le contenu est vide(Évite d'ajouter du vide)
  //Dans une fonction, quand le code rencontre un return, il s'arrête immédiatement. Il ne lit pas les lignes qui sont en dessous.
 
  //if (todo.value.trim() === "") return //s'il n'y'a que des espacements

  try{
    const response = await axios.post('/api/v1/Todolist/',{name: todo.value} )// on envoie un objet avec la method post à l'interieur le champ(ce que l'api attend) correspondant du model dans django
    addTodoList(response.data)// On envoie directement la réponse(donc ce que l'on vient de poster) de l'API Django au store
    console.log('liste ajouter', response.data)
    todo.value = '' // on vide

    // AU LIEU de faire un .push(), on recharge proprement la page 1
    // Comme ça, on a toujours exactement 5 listes à l'écran
    await initializeStore(1) //si jamais je fais un post pour éviter de casser la pagination d'une page 


  } catch(error) {
    console.log("Erreur lors de l'envoi:",error)  
    }
}
async function deletelist(idlist){

  try{
    await axios.delete(`/api/v1/list/${idlist}/`)// envoie l'id récuperer come parametre vers le backend pour faire le filtre et supprimer l'objet en question
    localStorage.setItem('my-lists', JSON.stringify(todolist.value))
    deleteList(idlist)

  } catch(error) {
    console.log("Erreur lors de la suppression:",error)  
    }
}

onMounted(()=>{
  initializeStore()// c'est ici que le get se fait
})

</script>

<template>
    <!-- Section Formulaire -->
    <section class="form-section">
      <div class="container">
        <form @submit.prevent="postlist" class="todo-form">
          <input 
            type="text" 
            v-model="todo" 
            placeholder="Nom de la nouvelle liste..."
            :disabled="isLoading"
          >
          <button :disabled="!todo || isLoading"><!-- désactiver si le todo est vide ou isLoading est vrai -->
            {{ isLoading ? 'Chargement...' : 'Ajouter une liste' }}
          </button>
        </form>
      </div>
    </section>
  <main>
  <div v-if="todolist.length === 0" class="nothing"><!-- un objet n'a pas de propriété length pour ça  c'est juste les tableaux -->
    <p>Vous n'avez encore aucune Liste</p>
  </div>
    <div v-else>
      <h1>Mes lists</h1>

      <div v-for="todo in todolist" :key="todo.id" class="list">
        <h2>{{ todo.name }}</h2>
        <div class="wrap-button">
          <div class="card-a">
            <router-link v-if="todo && todo.id" :to="{name:'detail', params:{id: todo.id}}">
              <p>voir plus</p>
            </router-link>
          </div>
          <button @click="deletelist(todo.id)" class="button-delete">supprimer</button>
        </div>
      </div>
     <div class="pagination-controls" v-if="!isLoading">
        <!-- On désactive s'il n'y a PAS de page précédente (!) -->
      <button :disabled="!hasPrev" @click="initializeStore(currentPage - 1)">Précédent</button>
        <span>Page {{ currentPage }}</span>
        <!-- On désactive s'il n'y a PAS de page suivante (!) -->
        <button :disabled="!hasNext" @click="initializeStore(currentPage + 1)">Suivant</button>
      </div>
    </div>
  </main>
</template>
<style scoped>

.nothing{
  font-weight: bold;
  font-size:2rem;
  background-color: aliceblue;
  padding:10px;
  margin-bottom: 20px;
  text-align: center;
  border-radius: 15px;  
}
h1{
  text-align: center;
  text-decoration: underline;
  margin-bottom: 20px;
}
.list{
    display:flex;
    justify-content: space-between;
    background-color: aliceblue;
    padding:20px;
    margin-bottom: 20px;
    text-align: center;
    border-radius: 15px;

}
.wrap-button{
  display:flex;
  align-items: center;
  gap:10px
}
a{
  color:black;
  text-decoration: none;
}
.card-a{
  background-color: rgb(97, 131, 97);
  border-radius: 5px;
  padding:8px
}
.button-delete{
  border:none;
  border-radius: 5px;
  font-size:1rem;
  font-weight: bold;
  padding:10px;
  cursor: pointer;
  background-color: rgb(238, 238, 198);
}

/* 3. Formulaire d'ajout */
.form-section {
  padding: 30px 0;
  background-color: #fff;
}

.todo-form {
  display: flex;
  gap: 10px;
}

.todo-form input {
  flex: 1;
  padding: 12px;
  border: 1px solid #ccc;
  border-radius: 8px;
  font-size: 1rem;
}

.todo-form button {
  padding: 12px 20px;
  background-color: #35495e;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: opacity 0.3s;
}

.todo-form button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* 4. Zone de contenu */
.main-content {
  padding-bottom: 50px;
}

.loader {
  text-align: center;
  padding: 20px;
  color: #666;
}
/* pagination */
.pagination-controls {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 20px;
  margin-top: 30px;
}
button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
