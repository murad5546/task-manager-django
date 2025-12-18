from django.contrib import admin
from .models import Task, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "category", "assignee", "deadline", "created_at")
    list_filter = ("status", "category")
    search_fields = ("title", "description")
    list_select_related = ("category", "assignee")
