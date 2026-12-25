from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('words', '0004_auto_20250927_0710'),
    ]

    operations = [
        migrations.AddField(
            model_name='word',
            name='example_sentence',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='word',
            name='example_translation',
            field=models.TextField(blank=True, default=''),
        ),
    ]
