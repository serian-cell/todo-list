from django.urls import path
from .views import Todolist, GetTodolist, DeleteTask, PostTask
urlpatterns = [
    path('Todolist/', Todolist.as_view()), 
    path('post/task/', PostTask.as_view()), 
    path('list/<int:pk>/', GetTodolist.as_view()),
    path('delete/task/<int:pk>/', DeleteTask.as_view()),
]
























