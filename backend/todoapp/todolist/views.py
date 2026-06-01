from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.generics import ListCreateAPIView, RetrieveDestroyAPIView, CreateAPIView,DestroyAPIView
from django.http import Http404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from .serializers import TaskSerializer, TodoListSerializer
from .models import TodoList, Task

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 5 # le nombre que l'on veut que l'on veut afficher par page, ça c'est juste pour cette views, mais on peut la retirer
    page_size_query_param = 'page_size'# le page_size_query_param autorise le Frontend à décider lui-même de la taille,pour eviter ça le mieux c'est retirer cette ligne
   #syntaxe: page_size_query_param = 'la_cle_que_tu_veux' le page_size au dessus est la clé utilisant dans l'url ce n'est pas celle de la 1er ligne ex:?page=1&page_size=10.
    max_page_size = 100 # le nombre de page permit

#Bon à savoir: la pagination s'applique automatiquement au generic et viewset mais pour les ApiViews il faut l'intégré manuellement
#aussi, si on veut une nombre de page global pour l'app on a pas besoin de créer une page pour la pagination 
#pour les listes

class Todolist(ListCreateAPIView):
    queryset = TodoList.objects.all().order_by('-id')
    serializer_class = TodoListSerializer
    pagination_class = StandardResultsSetPagination #on active la pagination ici, mais on ne pas crée de class pour la pagination on peut la retirer

""" class Todolist(APIView):#pour obtenir toute la liste et poster 
    
    def get(self, request, format=None):
        todolist = TodoList.objects.all()
        serializer = TodoListSerializer(todolist, many=True)
        return Response(serializer.data)

    def post(self, request, format=None):
        serializer = TodoListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
 """
#pour obtenir une liste en particuler et ses sous taches 

class GetTodolist(RetrieveDestroyAPIView):#par defaut les générics ne cherche qu'un seul pk
    queryset = TodoList.objects.all()
    serializer_class = TodoListSerializer

""" class GetTodolist(APIView):
    def get_object(self, pk):#ici pas besoin du request
        try:
            return TodoList.objects.get(pk=pk)
        except TodoList.DoesNotExist:
            raise Http404
        
    def get(self, request, pk, format=None):
        todolist = self.get_object(pk)
        serializer = TodoListSerializer(todolist)
        return Response(serializer.data)
    
    def delete(self, request,pk, format=None):#pour supprimer une liste
        todolist = self.get_object(pk)
        todolist.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)#renvoie juste un message et non des données c'est pour ça
    #qu'il n'y'a pas de response.data coté vue.js pour mettre à jour la variable présente car le message pourrait écraser ce qu'il contient
 """

#poster une tache apparteant à une liste précise
class PostTask(CreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

""" class PostTask(APIView):
    def post(self, request, format=None):
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)
 """

#pour supprimer une tache  d'une liste en particulier
class DeleteTask(DestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    #lookup_field = 'pk' # astuce pour utiliser plus d'un parametre, on faisant ça, ll cherchera l'objet avec ce champ 
    #lookup_url_kwarg #pour changer le nom du parametre dans l'url car par défaut c'est pk
""" class DeleteTask(APIView):#les deux parametres ne sont pas nécéssaire un seul suffot celui de l'enfant mais mettre les deux permet sécuriser la suppression
    def get_object(self, pk_todolist, pk):#ici pas besoin du request
        try:
            return Task.objects.filter(todolist__pk=pk_todolist).get(pk=pk)
        except Task.DoesNotExist:
            raise Http404
        
    def delete(self, request,pk_todolist, pk, format=None):
        task = self.get_object(pk_todolist,pk)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)#renvoie juste un message et non des données c'est pour ça
    #qu'il n'y'a pas de response.data coté vue.js pour mettre à jour la variable présente car le message pourrait écraser ce qu'il contient

     """







