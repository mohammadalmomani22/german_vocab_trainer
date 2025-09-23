from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Word

class WordResource(resources.ModelResource):
    class Meta:
        model = Word
        fields = ('id', 'article', 'word', 'translation', 'level')  # fields to import/export

@admin.register(Word)
class WordAdmin(ImportExportModelAdmin):
    resource_class = WordResource
    list_display = ('article', 'word', 'translation', 'level')
    search_fields = ('word', 'translation')
    list_filter = ('level', 'article')
