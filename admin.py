from django.contrib import admin
from .models import employee

class employeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'lastname', 'nationality', 'age', 'status', 'sport')

admin.site.register(employee, employeeAdmin)
