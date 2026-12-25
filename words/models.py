from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Word(models.Model):
    ARTICLE_CHOICES = [
        ('der', 'der'),
        ('die', 'die'),
        ('das', 'das'),
    ]

    article = models.CharField(max_length=3, choices=ARTICLE_CHOICES)
    word = models.CharField(max_length=100)
    translation = models.CharField(max_length=100)
    level = models.CharField(max_length=5, default='A1')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, null=True, blank=True)
    example_sentence = models.TextField(blank=True, default='')
    example_translation = models.TextField(blank=True, default='')

    class Meta:
        unique_together = ('article', 'word')

    def save(self, *args, **kwargs):
        # Auto-assign to General category if none specified
        if not self.category:
            general_cat, created = Category.objects.get_or_create(
                name='General',
                defaults={'slug': 'general'}
            )
            self.category = general_cat
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.article} {self.word} – {self.translation}"
