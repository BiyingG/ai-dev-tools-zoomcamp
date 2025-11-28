from django.contrib import admin

# Register your models here.
from .models import Todo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ['title', 'due_date', 'is_resolved', 'created_at']
    list_filter = ['is_resolved', 'due_date']
    search_fields = ['title', 'description']