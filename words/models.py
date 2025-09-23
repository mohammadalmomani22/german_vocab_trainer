from django.db import models

class Word(models.Model):
    ARTICLE_CHOICES = [
        ('der', 'der'),
        ('die', 'die'),
        ('das', 'das'),
    ]

    article = models.CharField(max_length=3, choices=ARTICLE_CHOICES)
    word = models.CharField(max_length=100)
    translation = models.CharField(max_length=100)
    level = models.CharField(max_length=5, default='A1')  # for future scalability


    class Meta:
        unique_together = ('article', 'word')

    def __str__(self):
        return f"{self.article} {self.word} – {self.translation}"
