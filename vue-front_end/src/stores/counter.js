import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import axios from 'axios'
export const useCounterStore = defineStore('counter', () => {

const todolist = ref([])// juste pour recevoir les listes, pas les enfants:tasks
const isLoading = ref(false)

const todoTotalLength = computed(()=> todolist.value.length)// vue que le get est fait ici on peut utiliser le .length sur todolist(qui est un tableau)
// attiention avec la pagination il n erenverra que le nombre d'objets que cette page possède(results) et non celle en BDD


// nouveaux états pour la pagination
const currentPage = ref(1)
const hasNext = ref(false)
const hasPrev = ref(false)
const totalCount = ref(0)

async function initializeStore(page= 1){// récupère toutes les liste
  
  isLoading.value = true //début
   // 1. D'ABORD, on charge ce qu'on a en mémoire locale pour afficher quelque chose vite
  if(localStorage.getItem('myLists')){
    todolist.value = JSON.parse(localStorage.getItem('myLists'))
  }// une fois fait, on recupère  les données de django
    try{
    const response = await axios.get(`/api/v1/Todolist/?page=${page}`)// recupère toute les listes
    todolist.value = response.data.results // la reponse qui permet justement de faire un .length  au dessus, le .results pour la pagination
    totalCount.value = response.data.count// le nombre total d'oject stocké en base de donnée, ici c'est le nombre total de liste
    hasNext.value = response.data.next !== null// true si une page suivante existe, aussi null est considéré comme false
    hasPrev.value = response.data.previous !== null // true si une page précédente existe
    currentPage.value = page


    localStorage.setItem('myLists', JSON.stringify(todolist.value))// enregistre les données reçu de django dans la mémoire du navigateur(cas ou il aurait un post il enregidtre)

  }catch(error){
    console.log("Erreur lors du chargement des listes", error)
  }finally{
    isLoading.value = false//fin
  }
}

function addTodoList(newList){
  todolist.value.push(newList)// pousser ou rajouter dans la todolist
  localStorage.setItem('myLists', JSON.stringify(todolist.value))
}
function deleteList(idList){
  todolist.value = todolist.value.filter(t=> t.id !== idList)
  localStorage.setItem('myLists', JSON.stringify(todolist.value))
}

  return {currentPage, hasNext, hasPrev, totalCount,deleteList, todolist, isLoading, initializeStore, addTodoList, todoTotalLength }
})
