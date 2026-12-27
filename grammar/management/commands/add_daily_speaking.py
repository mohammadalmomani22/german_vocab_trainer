from django.core.management.base import BaseCommand
from django.db import transaction

from grammar.models import GrammarCategory, GrammarQuestion, GrammarSubcategory
from words.models import Category, Word

CATEGORY_NAME = "Mohammad Daily Speaking"
CATEGORY_SLUG = "mohammad-daily-speaking"
LEVEL = "A1"

# The vocabulary quiz compares answers literally, so phrases are stored without
# closing punctuation and with a plain ' apostrophe.
# (german, english prompt, example, example translation)
WORDS = [
    # === Day 1: expressions ===
    ("ehrlich gesagt", "to be honest", "Ehrlich gesagt bin ich heute müde.", "To be honest, I'm tired today."),
    ("Kommt drauf an", "it depends", "Kommst du morgen? – Kommt drauf an.", "Are you coming tomorrow? – It depends."),
    ("Ich weiß noch nicht so recht", "I'm not quite sure yet", "Ich weiß noch nicht so recht, was ich machen soll.", "I'm not quite sure yet what I should do."),
    ("Ich bin noch am Überlegen", "I'm still thinking it over", "Ich bin noch am Überlegen, ob ich das Auto kaufe.", "I'm still thinking over whether to buy the car."),
    ("Mal schauen, wie's läuft", "let's see how it goes", "Morgen fange ich an. Mal schauen, wie's läuft.", "I start tomorrow. Let's see how it goes."),
    ("Das kriegen wir schon hin", "we'll manage", "Keine Sorge, das kriegen wir schon hin.", "Don't worry, we'll manage."),
    ("Ich hab keine Lust darauf", "I don't feel like it", "Alle gehen aus, aber ich hab keine Lust darauf.", "Everyone is going out, but I don't feel like it."),
    ("Ich kann mir das nicht leisten", "I can't afford it", "Das Auto ist zu teuer. Ich kann mir das nicht leisten.", "The car is too expensive. I can't afford it."),
    ("Das Problem ist, dass", "the problem is that…", "Das Problem ist, dass ich kein Auto hab.", "The problem is that I don't have a car."),
    ("Dazu kommt noch, dass", "on top of that…", "Dazu kommt noch, dass ich morgen arbeiten muss.", "On top of that, I have to work tomorrow."),
    ("Weißt du, was", "do you know what…", "Weißt du, was ich lustig finde?", "Do you know what I find funny?"),
    ("ach ja", "oh right", "Ach ja, ich hab noch eine Frage.", "Oh right, I have one more question."),
    ("in letzter Zeit", "lately", "In letzter Zeit arbeite ich viel.", "Lately I've been working a lot."),
    ("vor Kurzem", "not long ago", "Vor Kurzem war ich in Berlin.", "Not long ago I was in Berlin."),
    ("auf einmal", "all of a sudden", "Auf einmal waren alle weg.", "All of a sudden everyone was gone."),
    # === Day 1: words that connect speech ===
    ("eigentlich", "actually", "Eigentlich wollte ich zu Hause bleiben.", "Actually, I wanted to stay at home."),
    ("übrigens", "by the way", "Mein Bruder lebt übrigens in Deutschland.", "By the way, my brother lives in Germany."),
    ("deswegen", "that's why", "Ich bin krank, deswegen bleibe ich zu Hause.", "I'm sick, that's why I'm staying at home."),
    ("danach", "afterwards", "Wir haben gegessen. Danach sind wir nach Hause gegangen.", "We ate. Afterwards we went home."),
    ("leider", "unfortunately", "Leider hab ich keine Zeit.", "Unfortunately, I don't have time."),
    ("echt", "really (casual)", "Das Essen war echt gut.", "The food was really good."),
    # === Day 1: past forms for telling stories ===
    ("ich war", "I was", "Ich war gestern zu Hause.", "I was at home yesterday."),
    ("ich hatte", "I had", "Ich hatte keine Zeit.", "I had no time."),
    ("ich wollte", "I wanted", "Ich wollte dich anrufen.", "I wanted to call you."),
    ("ich musste", "I had to", "Ich musste gestern lange arbeiten.", "I had to work late yesterday."),
    ("ich konnte", "I was able to", "Ich konnte gestern gut schlafen.", "I was able to sleep well yesterday."),
]

GRAMMAR = [
    {
        "name": "dass-Satz",
        "slug": "dass-satz",
        "description": "After dass, the conjugated verb goes to the end.",
        "questions": [
            {
                "english": "The problem is that I don't have a car.",
                "german": "Das Problem ist, dass ich kein Auto hab.",
                "alternatives": ["Das Problem ist, dass ich kein Auto habe."],
                "explanation": "dass sends the verb to the end: ich hab kein Auto -> dass ich kein Auto hab. hab = spoken form of habe.",
            },
            {
                "english": "The problem is that it is too expensive.",
                "german": "Das Problem ist, dass es zu teuer ist.",
                "alternatives": [],
                "explanation": "es ist zu teuer -> dass es zu teuer ist.",
            },
            {
                "english": "On top of that, I am tired.",
                "german": "Dazu kommt noch, dass ich müde bin.",
                "alternatives": [],
                "explanation": "ich bin müde -> dass ich müde bin.",
            },
            {
                "english": "On top of that, I have to work tomorrow.",
                "german": "Dazu kommt noch, dass ich morgen arbeiten muss.",
                "alternatives": [],
                "explanation": "With a modal verb, the modal goes last: ich muss arbeiten -> dass ich arbeiten muss.",
            },
            {
                "english": "The problem was that I had no money.",
                "german": "Das Problem war, dass ich kein Geld hatte.",
                "alternatives": [],
                "explanation": "Same rule in the past: ich hatte kein Geld -> dass ich kein Geld hatte.",
            },
            {
                "english": "The problem was that I had to work yesterday.",
                "german": "Das Problem war, dass ich gestern arbeiten musste.",
                "alternatives": [],
                "explanation": "ich musste arbeiten -> dass ich arbeiten musste. The modal goes last.",
            },
        ],
    },
]


class Command(BaseCommand):
    help = "Add the 'Mohammad Daily Speaking' vocabulary and grammar (idempotent)"

    @transaction.atomic
    def handle(self, *args, **options):
        category, _ = Category.objects.get_or_create(
            name=CATEGORY_NAME, defaults={"slug": CATEGORY_SLUG}
        )

        created_words = 0
        for german, english, example, example_translation in WORDS:
            word, created = Word.objects.get_or_create(
                article="",
                word=german,
                defaults={
                    "translation": english,
                    "level": LEVEL,
                    "category": category,
                    "example_sentence": example,
                    "example_translation": example_translation,
                },
            )
            if created:
                created_words += 1
            elif word.category_id != category.id:
                self.stdout.write(self.style.WARNING(
                    f"  Already in '{word.category}', left as is: {german}"
                ))

        # display_order stays 0, so it is listed above the numbered roadmap.
        grammar_category, _ = GrammarCategory.objects.get_or_create(
            slug=CATEGORY_SLUG,
            defaults={
                "name": CATEGORY_NAME,
                "description": "Rules from my own daily conversations",
            },
        )

        created_questions = 0
        for group in GRAMMAR:
            subcategory, _ = GrammarSubcategory.objects.get_or_create(
                slug=group["slug"],
                grammar_category=grammar_category,
                defaults={"name": group["name"], "description": group["description"]},
            )
            for question in group["questions"]:
                _, created = GrammarQuestion.objects.get_or_create(
                    english_sentence=question["english"],
                    grammar_category=grammar_category,
                    defaults={
                        "german_answer": question["german"],
                        "alternative_answers": question["alternatives"],
                        "grammar_subcategory": subcategory,
                        "explanation": question["explanation"],
                    },
                )
                created_questions += created

        self.stdout.write(self.style.SUCCESS(
            f"Done! Added {created_words} words and {created_questions} grammar questions. "
            f"'{CATEGORY_NAME}' now has "
            f"{Word.objects.filter(category=category).count()} words and "
            f"{GrammarQuestion.objects.filter(grammar_category=grammar_category).count()} questions."
        ))
