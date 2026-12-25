from django.core.management.base import BaseCommand
from words.models import Word, Category

VERB_EXAMPLES = {
    "hören": ("Ich höre gern Musik.", "I like to listen to music."),
    "lesen": ("Ich lese jeden Abend ein Buch.", "I read a book every evening."),
    "schreiben": ("Ich schreibe eine E-Mail an meinen Chef.", "I write an email to my boss."),
    "fragen": ("Ich frage den Kellner nach der Speisekarte.", "I ask the waiter for the menu."),
    "antworten": ("Er antwortet auf meine Frage.", "He answers my question."),
    "markieren": ("Ich markiere die wichtigen Wörter.", "I highlight the important words."),
    "haben": ("Ich habe heute viel Arbeit.", "I have a lot of work today."),
    "suchen": ("Ich suche meine Schlüssel.", "I'm looking for my keys."),
    "kaufen": ("Ich kaufe Brot im Supermarkt.", "I buy bread at the supermarket."),
    "brauchen": ("Ich brauche ein Glas Wasser.", "I need a glass of water."),
}

NOUN_EXAMPLES = {
    "Brille": ("Ich brauche meine Brille zum Lesen.", "I need my glasses for reading."),
}

ADJ_EXAMPLES = {
    "schön": ("Die Stadt ist sehr schön.", "The city is very beautiful."),
    "toll": ("Das Essen war toll!", "The food was great!"),
}


class Command(BaseCommand):
    help = "Fix old PythonAnywhere words: add examples, remove duplicates, recategorize"

    def handle(self, *args, **options):
        fixed = 0
        deleted = 0

        verben_cat, _ = Category.objects.get_or_create(
            name="Verben", defaults={"slug": "verben"}
        )
        alltag_cat, _ = Category.objects.get_or_create(
            name="Alltag", defaults={"slug": "alltag"}
        )

        for w in Word.objects.filter(category__name="verb"):
            if w.word in VERB_EXAMPLES:
                ex, ex_t = VERB_EXAMPLES[w.word]
                w.example_sentence = ex
                w.example_translation = ex_t
                w.category = verben_cat
                w.save()
                fixed += 1
                self.stdout.write(f"  Fixed: {w.word}")

        for w in Word.objects.filter(category__name="adjective"):
            if w.word in ADJ_EXAMPLES:
                ex, ex_t = ADJ_EXAMPLES[w.word]
                w.example_sentence = ex
                w.example_translation = ex_t
                adj_cat, _ = Category.objects.get_or_create(
                    name="Adjektive", defaults={"slug": "adjektive"}
                )
                w.category = adj_cat
                w.save()
                fixed += 1
                self.stdout.write(f"  Fixed: {w.word}")

        for w in Word.objects.filter(category__name="noun"):
            if w.word in NOUN_EXAMPLES:
                ex, ex_t = NOUN_EXAMPLES[w.word]
                w.example_sentence = ex
                w.example_translation = ex_t
                w.category = alltag_cat
                w.save()
                fixed += 1
                self.stdout.write(f"  Fixed: {w.word}")
            else:
                new_match = Word.objects.filter(word=w.word).exclude(category__name="noun").first()
                if new_match:
                    w.delete()
                    deleted += 1
                    self.stdout.write(f"  Deleted duplicate: {w.word}")

        for cat_name in ["adjective", "noun", "verb"]:
            try:
                cat = Category.objects.get(name=cat_name)
                if cat.word_set.count() == 0:
                    cat.delete()
                    self.stdout.write(f"  Deleted empty category: {cat_name}")
            except Category.DoesNotExist:
                pass

        no_ex = Word.objects.filter(example_sentence="").count()
        total = Word.objects.count()
        self.stdout.write(
            self.style.SUCCESS(
                f"\nDone! Fixed {fixed}, deleted {deleted} duplicates. "
                f"Total: {total} words. Without examples: {no_ex}"
            )
        )
