from django.contrib import admin

from .models import ExampleModel

@admin.register(ExampleModel)
class ExampleModelAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name', 'description')
    ordering = ('-created_at',)
    sortable_by = ('name', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    fields = ('name', 'description', 'created_at', 'updated_at')
    list_display_links = ('name',)
    list_editable = ('description',)
    list_per_page = 10