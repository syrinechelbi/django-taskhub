from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Project, Task


@login_required
def projects_list(request):
    projects = Project.objects.filter(owner=request.user)
    return render(request, "tasks/templates/projects_list.html", {"projects": projects})


@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)
    tasks = project.tasks.all()
    return render(
        request,
        "tasks/templates/project_detail.html",
        {"project": project, "tasks": tasks},
    )


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    comments = task.comments.all()
    return render(
        request,
        "tasks/templates/task_detail.html",
        {"task": task, "comments": comments},
    )
