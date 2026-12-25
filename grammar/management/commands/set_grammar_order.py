from django.core.management.base import BaseCommand
from grammar.models import GrammarCategory

GRAMMAR_ORDER = [
    ("nominativ", "Nominativ", "Who does the action — der, die, das basics"),
    ("akkusativ", "Akkusativ", "Who receives the action — den, die, das"),
    ("w-frage", "W-Frage", "How to ask questions — wo, was, wer, wann..."),
    ("frage", "Ja/Nein Frage", "Yes/No questions — verb-first pattern"),
    ("Negation", "Negation", "How to say no — nicht and kein"),
    ("modalverben", "Modalverben", "Must, want, can — müssen, wollen, können"),
    ("dativ", "Dativ", "To whom, with whom — dem, der, dem"),
    ("trennbare_verben", "Trennbare Verben", "Separable verbs — anfangen, aufmachen..."),
    ("Perfekt", "Perfekt", "Past tense — what you did yesterday"),
    ("Konjunktionen", "Konjunktionen", "Connecting sentences — und, aber, weil"),
    ("Präpositionen", "Präpositionen", "Prepositions — in, auf, mit, nach..."),
    ("Possessivpronomen", "Possessivpronomen", "My, your, his — mein, dein, sein"),
    ("Imperativ", "Imperativ", "Commands and requests — Mach! Kommen Sie!"),
    ("Präteritum", "Präteritum", "Written/formal past — war, hatte, ging"),
    ("Reflexive Verben", "Reflexive Verben", "Reflexive verbs — sich waschen, sich freuen"),
    ("Adjektivdeklination", "Adjektivdeklination", "Adjective endings — ein großer Mann"),
    ("Komparativ und Superlativ", "Komparativ und Superlativ", "Bigger, biggest — größer, am größten"),
    ("Konjunktiv II", "Konjunktiv II", "Would, could — hätte, wäre, könnte"),
    ("Relativsätze", "Relativsätze", "Relative clauses — der Mann, der..."),
    ("Passiv", "Passiv", "Passive voice — es wird gemacht"),
]


class Command(BaseCommand):
    help = "Set display order and rename grammar categories"

    def handle(self, *args, **options):
        for i, (old_name, new_name, desc) in enumerate(GRAMMAR_ORDER, 1):
            try:
                cat = GrammarCategory.objects.get(name=old_name)
            except GrammarCategory.DoesNotExist:
                try:
                    cat = GrammarCategory.objects.get(name=new_name)
                except GrammarCategory.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f"  {i:2d}. {new_name} — NOT FOUND"))
                    continue

            cat.display_order = i
            if old_name != new_name:
                cat.name = new_name
            if desc:
                cat.description = desc
            cat.save()
            self.stdout.write(f"  {i:2d}. {new_name}")

        self.stdout.write(self.style.SUCCESS("\nDone! Grammar categories ordered and renamed."))
