from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'status',
        'featured',
        'created_at',
    )

    list_filter = (
        'status',
        'featured',
    )

    search_fields = (
        'title',
        'description',
        'technologies',
    )

    list_editable = (
        'status',
        'featured',
    )
