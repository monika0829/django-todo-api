from django.urls import path
from .views import (
    home,
    task_list_view,
    pending_tasks_view,
    completed_tasks_view,
    add_task_view,
    update_task_view,
    delete_task_view
)

urlpatterns = [
    path("", home, name="home"),
    path("tasks/", task_list_view, name="task_list"),
    path("tasks/pending/", pending_tasks_view, name="pending_tasks"),
    path("tasks/completed/", completed_tasks_view, name="completed_tasks"),
    path("add/", add_task_view, name="add_task"),
    path("update/<int:pk>/", update_task_view, name="update_task"),
    path("delete/<int:pk>/", delete_task_view, name="delete_task"),
]
