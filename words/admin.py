from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from import_export.results import Error
from import_export.fields import Field
from .models import Word

class WordResource(resources.ModelResource):
    class Meta:
        model = Word
        fields = ('article', 'word', 'translation', 'level')
        import_id_fields = ('article', 'word')
        skip_unchanged = True
        report_skipped = True

    def before_import_row(self, row, **kwargs):
        # Ensure level is set for new words
        if not row.get('level'):
            row['level'] = 'A1'

    def get_or_init_instance(self, instance_loader, row):
        """Handle existing instances by article+word combination"""
        article = row.get('article', '').strip()
        word = row.get('word', '').strip()
        
        if article and word:
            existing = Word.objects.filter(article=article, word=word).first()
            if existing:
                return existing, False  # existing instance, not new
        
        # Return new instance
        return Word(), True

@admin.register(Word)
class WordAdmin(ImportExportModelAdmin):
    resource_class = WordResource
    list_display = ('article', 'word', 'translation', 'level')
    search_fields = ('word', 'translation')
    list_filter = ('level', 'article')
