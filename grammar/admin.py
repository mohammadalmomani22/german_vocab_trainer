from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import GrammarCategory, GrammarSubcategory, GrammarQuestion

class GrammarQuestionResource(resources.ModelResource):
    class Meta:
        model = GrammarQuestion
        fields = ('english_sentence', 'german_answer', 'alternative_answers', 'grammar_category', 'grammar_subcategory', 'explanation')
        import_id_fields = ('english_sentence',)
        skip_unchanged = True
        report_skipped = True

    def before_import_row(self, row, **kwargs):
        # Handle grammar category - normalize to lowercase and create if needed
        grammar_name = row.get('grammar_category', '').strip()
        if grammar_name:
            grammar_name = grammar_name.lower()
            grammar_cat, created = GrammarCategory.objects.get_or_create(
                name=grammar_name,
                defaults={'slug': grammar_name.replace(' ', '-')}
            )
            row['grammar_category'] = grammar_cat.id
        else:
            # Reject row if no grammar category
            raise ValueError("Grammar category is required")

        # Handle grammar subcategory - create if needed
        subcategory_name = row.get('grammar_subcategory', '').strip()
        if subcategory_name:
            subcategory_name = subcategory_name.lower()
            subcategory, created = GrammarSubcategory.objects.get_or_create(
                name=subcategory_name,
                grammar_category=grammar_cat,
                defaults={'slug': subcategory_name.replace(' ', '-')}
            )
            row['grammar_subcategory'] = subcategory.id

        # Handle alternative answers - convert string to list if needed
        alt_answers = row.get('alternative_answers', '')
        if alt_answers and isinstance(alt_answers, str):
            # Split by semicolon or comma and clean up
            alternatives = [alt.strip() for alt in alt_answers.replace(';', ',').split(',') if alt.strip()]
            row['alternative_answers'] = alternatives

    def get_or_init_instance(self, instance_loader, row):
        """Handle existing instances by english_sentence"""
        english_sentence = row.get('english_sentence', '').strip()
        
        if english_sentence:
            existing = GrammarQuestion.objects.filter(english_sentence=english_sentence).first()
            if existing:
                return existing, False  # existing instance, not new
        
        # Return new instance
        return GrammarQuestion(), True

@admin.register(GrammarCategory)
class GrammarCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    search_fields = ('name',)
    readonly_fields = ('slug', 'created_at')

@admin.register(GrammarSubcategory)
class GrammarSubcategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'grammar_category', 'slug', 'created_at')
    search_fields = ('name', 'grammar_category__name')
    list_filter = ('grammar_category',)
    readonly_fields = ('slug', 'created_at')

@admin.register(GrammarQuestion)
class GrammarQuestionAdmin(ImportExportModelAdmin):
    resource_class = GrammarQuestionResource
    list_display = ('english_sentence', 'german_answer', 'grammar_category', 'grammar_subcategory')
    search_fields = ('english_sentence', 'german_answer')
    list_filter = ('grammar_category', 'grammar_subcategory')
    readonly_fields = ('created_at',)