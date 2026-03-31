from django.shortcuts import render
from .models import Info, Education, Project, skills, contacts

def index(request):
    return render(request, 'index.html', {
        'Info': Info.objects.all(),
        'Education': Education.objects.all(),
        'Project': Project.objects.all(),
        'skills': skills.objects.all(),
        'contacts': contacts.objects.all(),
    })