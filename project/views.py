from django.shortcuts import render

# Create your views here.
from project.models import project


def project_index(request):
    projects = project.objects.all()
    contex = {
        'projects': projects,
    }
    return render(request, 'project_index.html', contex)


def project_detail(request, pk):
    projecte = project.objects.get(pk=pk)
    contex = {
        'project':projecte
    }
    return render(request, 'project_detail.html', contex)