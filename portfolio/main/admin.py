from django.contrib import admin
from .models import Info, Education, Project, skills, contacts

admin.site.register(Info)
admin.site.register(Education)
admin.site.register(Project)
admin.site.register(skills)
admin.site.register(contacts)