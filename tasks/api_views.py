from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Task
from rest_framework import generics
from .serializers import TaskSerializer

class TaskListCreateAPI(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

class TaskDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

@api_view(['GET'])
def task_list_api(request):
    tasks = Task.objects.all().values(
        'id', 'title', 'description', 'due_date', 'status'
    )
    return Response(tasks)
