from django.shortcuts import render, redirect, get_object_or_404
from .models import Task



def home(request):
    return render(request, "tasks/home.html")

def task_list_view(request):
    status = request.GET.get("status")

    tasks = Task.objects.all().order_by("-created_at")

    if status == "pending":
        tasks = tasks.filter(status="pending")
    elif status == "completed":
        tasks = tasks.filter(status="completed")

    return render(request, "tasks/task_list.html", {
        "tasks": tasks,
        "page_title": status.capitalize() + " Tasks" if status else "All Tasks"
    })

def pending_tasks_view(request):
    """
    Shows only pending tasks
    """
    tasks = Task.objects.filter(status="Pending").order_by("-created_at")
    return render(request, "tasks/task_list.html", {
        "tasks": tasks,
        "page_title": "Pending Tasks"
    })


def completed_tasks_view(request):
    """
    Shows only completed tasks
    """
    tasks = Task.objects.filter(status="Completed").order_by("-created_at")
    return render(request, "tasks/task_list.html", {
        "tasks": tasks,
        "page_title": "Completed Tasks"
    })



def add_task_view(request):
    if request.method == "POST":
        Task.objects.create(
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            due_date=request.POST.get("due_date"),
            status=request.POST.get("status")
        )
        return redirect("home")

    return render(request, "tasks/add_task.html")



def update_task_view(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.title = request.POST.get("title")
        task.description = request.POST.get("description")
        task.due_date = request.POST.get("due_date")
        task.status = request.POST.get("status")
        task.save()
        return redirect("task_list")

    return render(request, "tasks/update_task.html", {"task": task})



def delete_task_view(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect("task_list")
