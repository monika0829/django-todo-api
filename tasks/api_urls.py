from django.urls import path
from .api_views import task_list_api,TaskListCreateAPI, TaskDetailAPI
urlpatterns = [
    path('tasks/', task_list_api, name='api_tasks'),
    path('tasks/', TaskListCreateAPI.as_view(), name='api_tasks'),
    path('tasks/<int:pk>/', TaskDetailAPI.as_view(), name='api_task_detail'),
]
