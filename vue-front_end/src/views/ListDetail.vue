<script setup>
import axios from 'axios'
import {ref, onMounted} from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const todoTask = ref({
    tasks:[]// les taches uniquement lié à ce todo
})
const task = ref('')
async function getList(){
  const pk = route.params.id
  try{
    const response =  await axios.get(`/api/v1/list/${pk}/`)
    todoTask.value = response.data
    }catch(error) {
      console.log(error)
    }
}

async function postTask(){
  const pk = route.params.id
  if (!task.value) return // si le contenu est vide(Évite d'ajouter du vide)
  //Dans une fonction, quand le code rencontre un return, il s'arrête immédiatement. Il ne lit pas les lignes qui sont en dessous.
 
  //if (todo.value.trim() === "") return //s'il n'y'a que des espacements

  try{
       // 1. On envoie l'ID de la liste sous le nom attendu par Django (ex: todolist)
    const response = await axios.post('/api/v1/post/task/',{name: task.value,"todolist": pk } )// todolist ici est le champ du model(le nom du foreignkey:c'est lui qui li parent à l'enfant)
   
    //2. On ajoute la tâche reçue au tableau local pour qu'elle apparaisse direct
    todoTask.value.tasks.push(response.data)// On envoie directement la réponse(donc ce que l'on vient de poster) de l'API Django au store
    
    console.log('tache ajouter', response.data)
    task.value = '' // on vide

  } catch(error) {
    console.log("Erreur lors de l'envoi:",error)  
    }
}


async function deleteTask(taskPk){
  
  try{
    await axios.delete(`/api/v1/delete/task/${taskPk}/`)// toujours mettre ${} quand l'api doit recevoir des parametres
    todoTask.value.tasks = todoTask.value.tasks.filter(task => task.id !== taskPk)//pour filtrer coté vue.js
    //pas de todoTask.value = response.data car ici on ne reçoit qu'un message et non des données
    console.log('Tache supprimer')


  } catch(error) {
    console.log("erreur lors de la suppression:",error)  
    }
}
onMounted(()=>{
  getList()
})

</script>

<template>
    <!-- Section Formulaire -->
    <section class="form-section">
      <div class="container">
        <form @submit.prevent="postTask" class="todo-form">
          <input 
            type="text" 
            v-model="task" 
            placeholder="Nom de la nouvelle tache..."
          >
          <button :disabled="!task"><!-- désactiver si le todo est vide ou isLoading est vrai -->
            Ajouter une tache
          </button>
        </form>
      </div>
    </section>
    <h1>{{ todoTask.name }}</h1>
  <div v-if="todoTask.tasks.length === 0" class="nothing"><!-- un objet n'a pas de propriété length pour ça  c'est juste les tableaux -->
    <p>Vous n'avez aucune Tache ici</p>
  </div>
  <div v-else>
    <div v-for="task in todoTask.tasks" :key="task.id" class="list">
        <h2>{{ task.name }}</h2>
      <div class="wrap-button">
      <div class="card-a">
      </div>
       <button @click="deleteTask(task.id)" class="button-delete">supprimer</button>
    </div>
    </div>
  </div>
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
    background-color: aliceblue;
    padding:10px;
    margin-bottom: 20px;
    text-align: center;
    border-radius: 15px;
}
.wrap-button{
  display:flex;
  flex-flow: column;
  align-items: center;
  gap:10px
}
a{
  color:black;
  text-decoration: none;
}


.button-delete{
  border:none;
  border-radius: 10px;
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


</style>


















