from rest_framework import serializers # on importe ujste les seriailizers
from .models import TodoList, Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ('id', 'name', 'todolist')

class TodoListSerializer(serializers.ModelSerializer):
        tasks = TaskSerializer(many=True, read_only=True)
        class Meta:
            model= TodoList
            fields = ('id', 'name','tasks')






















