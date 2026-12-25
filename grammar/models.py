from django.db import models
from django.utils.text import slugify

class GrammarCategory(models.Model):
    """Main grammar categories like Akkusativ, Dativ, etc."""
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name_plural = 'Grammar Categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            # Replace problematic characters before slugifying
            clean_name = self.name.replace('/', '-').replace('\\', '-').replace(':', '-')
            self.slug = slugify(clean_name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class GrammarSubcategory(models.Model):
    """Subcategories within grammar like Possessivpronomen in Akkusativ"""
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=50, blank=True)
    grammar_category = models.ForeignKey(GrammarCategory, on_delete=models.CASCADE, related_name='subcategories')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        unique_together = ('name', 'grammar_category')
        verbose_name_plural = 'Grammar Subcategories'

    def save(self, *args, **kwargs):
        if not self.slug:
            # Replace problematic characters before slugifying
            clean_name = self.name.replace('/', '-').replace('\\', '-').replace(':', '-')
            self.slug = slugify(clean_name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.grammar_category.name} - {self.name}"

class GrammarQuestion(models.Model):
    """Individual grammar questions"""
    english_sentence = models.TextField()
    german_answer = models.TextField()
    alternative_answers = models.JSONField(default=list, blank=True)  # For multiple correct answers
    grammar_category = models.ForeignKey(GrammarCategory, on_delete=models.CASCADE)
    grammar_subcategory = models.ForeignKey(GrammarSubcategory, on_delete=models.CASCADE, null=True, blank=True)
    explanation = models.TextField(blank=True)  # Grammar rule explanation
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.english_sentence[:50]}... → {self.german_answer[:30]}..."