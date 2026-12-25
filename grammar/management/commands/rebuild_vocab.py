from django.core.management.base import BaseCommand
from words.models import Word, Category


WORDS_TO_DELETE = [
    # animals - keep only Hund, Katze
    "Fisch", "Tier", "Vogel", "Kuh", "Esel", "Hahn", "Henne", "Maus",
    "Hase", "Ratte", "Ente", "Gans", "Schildkröte", "Löwe", "Tiger",
    "Bär", "Schlange", "Affe", "Ziege", "Hamster", "Papagei",
    # shapes - all
    "Dreieck", "Quadrat", "Kreis", "Rechteck",
    # classroom - keep Buch, Tasche, Rucksack
    "Tafel", "Bleistift", "Kuli", "Radiergummi", "Heft", "Lineal", "Schere",
    # General - outdated/useless
    "Kreide", "Papier", "CD-Player", "Kursbuch", "Füller", "Lehrplakat",
    "Overheadprojektor", "Videorekorder", "Semester", "Sekretärin",
    "Gitarre", "Mode", "Model", "Ballett", "Studentenwohnheim",
    "Konzert", "Computer",
]

CATEGORIES_TO_DELETE = ["animals", "shapes", "colors", "days & months"]

NEW_WORDS = [
    # === VERBEN (most critical gap!) ===
    {
        "category": "Verben",
        "words": [
            ("die", "Arbeit", "work/job", "", ""),  # placeholder, already exists in General
            # Daily routine
            ("das", "Essen", "food/eating", "Das Essen im Restaurant ist lecker.", "The food at the restaurant is delicious."),
            ("das", "Trinken", "drinking/beverage", "Trinken Sie genug Wasser.", "Drink enough water."),
            ("das", "Kochen", "cooking", "Das Kochen macht mir Spaß.", "Cooking is fun for me."),
            ("das", "Schlafen", "sleeping", "Nach dem Essen brauche ich Schlafen.", "After eating I need sleep."),
            ("das", "Lernen", "learning/studying", "Das Lernen von Deutsch ist wichtig.", "Learning German is important."),
            ("das", "Lesen", "reading", "Ich mag das Lesen am Abend.", "I like reading in the evening."),
            ("das", "Sprechen", "speaking", "Das Sprechen auf Deutsch ist schwer.", "Speaking in German is hard."),
            ("das", "Einkaufen", "shopping/grocery shopping", "Ich gehe zum Einkaufen in den Supermarkt.", "I go shopping at the supermarket."),
            ("das", "Reisen", "traveling", "Das Reisen nach Deutschland ist mein Traum.", "Traveling to Germany is my dream."),
            ("das", "Schwimmen", "swimming", "Im Sommer gehe ich gern schwimmen.", "In summer I like to go swimming."),
            ("das", "Laufen", "running/walking", "Das Laufen im Park ist schön.", "Running in the park is nice."),
            ("das", "Warten", "waiting", "Das Warten am Flughafen ist langweilig.", "Waiting at the airport is boring."),
            ("das", "Treffen", "meeting", "Das Treffen mit Freunden ist wichtig.", "Meeting with friends is important."),
        ],
    },
    # === ESSEN & TRINKEN ===
    {
        "category": "Essen & Trinken",
        "words": [
            ("das", "Brot", "bread", "Ich kaufe frisches Brot im Supermarkt.", "I buy fresh bread at the supermarket."),
            ("das", "Brötchen", "bread roll", "Zum Frühstück esse ich ein Brötchen mit Butter.", "For breakfast I eat a bread roll with butter."),
            ("die", "Butter", "butter", "Die Butter ist im Kühlschrank.", "The butter is in the fridge."),
            ("der", "Käse", "cheese", "Ich möchte ein Brötchen mit Käse, bitte.", "I would like a bread roll with cheese, please."),
            ("die", "Wurst", "sausage", "In Deutschland isst man viel Wurst.", "In Germany people eat a lot of sausage."),
            ("das", "Fleisch", "meat", "Ich koche Fleisch mit Reis.", "I cook meat with rice."),
            ("das", "Hähnchen", "chicken", "Das Hähnchen im Restaurant ist sehr gut.", "The chicken at the restaurant is very good."),
            ("der", "Reis", "rice", "Ich esse jeden Tag Reis.", "I eat rice every day."),
            ("die", "Nudeln", "pasta/noodles", "Die Kinder essen gern Nudeln.", "The children like to eat pasta."),
            ("die", "Kartoffel", "potato", "In Deutschland isst man viele Kartoffeln.", "In Germany people eat a lot of potatoes."),
            ("der", "Salat", "salad", "Ich bestelle einen Salat im Restaurant.", "I order a salad at the restaurant."),
            ("das", "Gemüse", "vegetables", "Gemüse ist gesund.", "Vegetables are healthy."),
            ("das", "Obst", "fruit", "Ich kaufe Obst im Supermarkt.", "I buy fruit at the supermarket."),
            ("das", "Wasser", "water", "Ein Glas Wasser, bitte.", "A glass of water, please."),
            ("der", "Kaffee", "coffee", "Ich trinke jeden Morgen Kaffee.", "I drink coffee every morning."),
            ("der", "Tee", "tea", "Am Abend trinke ich gern Tee.", "In the evening I like to drink tea."),
            ("die", "Milch", "milk", "Ich trinke Kaffee mit Milch.", "I drink coffee with milk."),
            ("der", "Saft", "juice", "Die Kinder trinken Saft.", "The children drink juice."),
            ("das", "Bier", "beer", "In Deutschland trinkt man viel Bier.", "In Germany people drink a lot of beer."),
            ("die", "Suppe", "soup", "Bei kaltem Wetter esse ich gern Suppe.", "In cold weather I like to eat soup."),
            ("der", "Kuchen", "cake", "Meine Mutter macht den besten Kuchen.", "My mother makes the best cake."),
            ("der", "Zucker", "sugar", "Kaffee ohne Zucker, bitte.", "Coffee without sugar, please."),
            ("das", "Salz", "salt", "Die Suppe braucht mehr Salz.", "The soup needs more salt."),
            ("das", "Ei", "egg", "Zum Frühstück esse ich ein Ei mit Brot.", "For breakfast I eat an egg with bread."),
            ("das", "Frühstück", "breakfast", "Das Frühstück im Hotel ist sehr gut.", "The breakfast at the hotel is very good."),
            ("das", "Mittagessen", "lunch", "Um zwölf Uhr esse ich Mittagessen.", "At twelve o'clock I eat lunch."),
            ("das", "Abendessen", "dinner", "Ich koche Abendessen für meine Familie.", "I cook dinner for my family."),
            ("das", "Getränk", "drink/beverage", "Was möchten Sie als Getränk?", "What would you like as a drink?"),
        ],
    },
    # === ADJEKTIVE ===
    {
        "category": "Adjektive",
        "words": [
            ("das", "Gut", "good", "Das Essen ist gut.", "The food is good."),
            ("das", "Schlecht", "bad", "Das Wetter ist heute schlecht.", "The weather is bad today."),
            ("das", "Schön", "beautiful/nice", "Die Stadt ist sehr schön.", "The city is very beautiful."),
            ("das", "Groß", "big/tall", "Das Haus ist groß.", "The house is big."),
            ("das", "Klein", "small/short", "Die Wohnung ist klein, aber schön.", "The apartment is small but nice."),
            ("das", "Heiß", "hot", "Der Kaffee ist noch heiß.", "The coffee is still hot."),
            ("das", "Kalt", "cold", "Das Wasser ist zu kalt.", "The water is too cold."),
            ("das", "Warm", "warm", "Heute ist es warm.", "Today it's warm."),
            ("das", "Teuer", "expensive", "Das Hotel ist sehr teuer.", "The hotel is very expensive."),
            ("das", "Billig", "cheap", "Das Essen hier ist billig und gut.", "The food here is cheap and good."),
            ("das", "Schnell", "fast", "Der Zug ist sehr schnell.", "The train is very fast."),
            ("das", "Langsam", "slow", "Bitte sprechen Sie langsam.", "Please speak slowly."),
            ("das", "Neu", "new", "Ich habe ein neues Handy.", "I have a new phone."),
            ("das", "Alt", "old", "Das Haus ist alt, aber schön.", "The house is old but nice."),
            ("das", "Lecker", "delicious", "Das Hähnchen ist sehr lecker.", "The chicken is very delicious."),
            ("das", "Müde", "tired", "Nach der Arbeit bin ich immer müde.", "After work I am always tired."),
            ("das", "Hungrig", "hungry", "Ich bin hungrig, lass uns essen gehen.", "I'm hungry, let's go eat."),
            ("das", "Krank", "sick", "Ich bin krank, ich gehe zum Arzt.", "I'm sick, I'm going to the doctor."),
            ("das", "Gesund", "healthy", "Obst und Gemüse sind gesund.", "Fruit and vegetables are healthy."),
            ("das", "Wichtig", "important", "Deutsch lernen ist wichtig.", "Learning German is important."),
            ("das", "Richtig", "correct/right", "Die Antwort ist richtig.", "The answer is correct."),
            ("das", "Falsch", "wrong/false", "Das ist falsch, versuche es noch einmal.", "That's wrong, try again."),
            ("das", "Frei", "free/available", "Ist dieser Platz frei?", "Is this seat free?"),
            ("das", "Voll", "full", "Der Bus ist voll.", "The bus is full."),
            ("das", "Laut", "loud", "Die Musik ist zu laut.", "The music is too loud."),
            ("das", "Leise", "quiet", "Bitte sei leise, das Kind schläft.", "Please be quiet, the child is sleeping."),
            ("das", "Sauber", "clean", "Das Zimmer ist sauber.", "The room is clean."),
            ("das", "Schwer", "heavy/difficult", "Die Prüfung ist schwer.", "The exam is difficult."),
            ("das", "Leicht", "light/easy", "Die Frage ist leicht.", "The question is easy."),
            ("das", "Offen", "open", "Die Tür ist offen.", "The door is open."),
        ],
    },
    # === MENGEN & ADVERBIEN (no numbers, user knows them) ===
    {
        "category": "Mengen & Adverbien",
        "words": [
            ("das", "Viel", "much/a lot", "Ich habe heute viel Arbeit.", "I have a lot of work today."),
            ("das", "Wenig", "little/few", "Ich habe wenig Zeit.", "I have little time."),
            ("das", "Genug", "enough", "Ich habe genug Geld.", "I have enough money."),
            ("das", "Mehr", "more", "Ich brauche mehr Zeit.", "I need more time."),
            ("das", "Bisschen", "a bit", "Ich spreche ein bisschen Deutsch.", "I speak a bit of German."),
            ("das", "Immer", "always", "Ich trinke immer Kaffee am Morgen.", "I always drink coffee in the morning."),
            ("das", "Oft", "often", "Ich gehe oft in den Park.", "I often go to the park."),
            ("das", "Manchmal", "sometimes", "Manchmal esse ich im Restaurant.", "Sometimes I eat at the restaurant."),
            ("das", "Selten", "rarely", "Ich fahre selten mit dem Bus.", "I rarely take the bus."),
            ("das", "Nie", "never", "Ich trinke nie Bier.", "I never drink beer."),
            ("das", "Schon", "already", "Ich habe schon gegessen.", "I have already eaten."),
            ("das", "Noch", "still/yet", "Bist du noch müde?", "Are you still tired?"),
            ("das", "Sehr", "very", "Das Essen ist sehr lecker.", "The food is very delicious."),
            ("das", "Jetzt", "now", "Ich muss jetzt gehen.", "I have to go now."),
            ("das", "Heute", "today", "Heute ist das Wetter schön.", "Today the weather is nice."),
            ("das", "Morgen", "tomorrow", "Morgen gehe ich einkaufen.", "Tomorrow I go shopping."),
            ("das", "Gestern", "yesterday", "Gestern war ich im Restaurant.", "Yesterday I was at the restaurant."),
            ("das", "Später", "later", "Ich rufe dich später an.", "I'll call you later."),
            ("das", "Bald", "soon", "Der Bus kommt bald.", "The bus comes soon."),
            ("das", "Gern", "gladly/with pleasure", "Ich koche gern.", "I like to cook."),
            ("das", "Zusammen", "together", "Wir essen zusammen.", "We eat together."),
            ("das", "Allein", "alone", "Ich wohne allein.", "I live alone."),
            ("das", "Vielleicht", "maybe/perhaps", "Vielleicht gehen wir morgen ins Kino.", "Maybe we'll go to the cinema tomorrow."),
        ],
    },
    # === RESTAURANT & HOTEL ===
    {
        "category": "Restaurant & Hotel",
        "words": [
            ("die", "Speisekarte", "menu", "Kann ich bitte die Speisekarte haben?", "Can I have the menu, please?"),
            ("die", "Rechnung", "bill/check", "Die Rechnung, bitte.", "The bill, please."),
            ("das", "Trinkgeld", "tip", "In Deutschland gibt man oft Trinkgeld.", "In Germany you often give a tip."),
            ("die", "Reservierung", "reservation", "Ich habe eine Reservierung für zwei.", "I have a reservation for two."),
            ("die", "Bestellung", "order", "Ist Ihre Bestellung fertig?", "Is your order ready?"),
            ("die", "Vorspeise", "appetizer/starter", "Als Vorspeise nehme ich die Suppe.", "As a starter I'll have the soup."),
            ("das", "Hauptgericht", "main course", "Als Hauptgericht möchte ich Hähnchen.", "As main course I'd like chicken."),
            ("die", "Nachspeise", "dessert", "Möchten Sie eine Nachspeise?", "Would you like a dessert?"),
            ("das", "Einzelzimmer", "single room", "Ich brauche ein Einzelzimmer für zwei Nächte.", "I need a single room for two nights."),
            ("das", "Doppelzimmer", "double room", "Haben Sie ein Doppelzimmer frei?", "Do you have a double room available?"),
            ("der", "Schlüssel", "key", "Kann ich bitte den Schlüssel für Zimmer 5?", "Can I please have the key for room 5?"),
            ("die", "Nacht", "night", "Wie viel kostet eine Nacht?", "How much does one night cost?"),
        ],
    },
    # === REISEN & TRANSPORT ===
    {
        "category": "Reisen & Transport",
        "words": [
            ("die", "Fahrkarte", "ticket (transport)", "Ich kaufe eine Fahrkarte am Bahnhof.", "I buy a ticket at the train station."),
            ("der", "Flug", "flight", "Mein Flug ist um acht Uhr.", "My flight is at eight o'clock."),
            ("die", "Verspätung", "delay", "Der Zug hat zehn Minuten Verspätung.", "The train has a ten-minute delay."),
            ("der", "Ausgang", "exit", "Wo ist der Ausgang?", "Where is the exit?"),
            ("der", "Eingang", "entrance", "Der Eingang ist rechts.", "The entrance is on the right."),
            ("der", "Koffer", "suitcase", "Mein Koffer ist schwer.", "My suitcase is heavy."),
            ("der", "Pass", "passport", "Haben Sie Ihren Pass?", "Do you have your passport?"),
            ("das", "Gleis", "platform/track", "Der Zug fährt von Gleis drei ab.", "The train departs from platform three."),
            ("die", "Ankunft", "arrival", "Die Ankunft ist um fünf Uhr.", "The arrival is at five o'clock."),
            ("die", "Abfahrt", "departure", "Die Abfahrt ist in zehn Minuten.", "The departure is in ten minutes."),
            ("die", "Richtung", "direction", "In welche Richtung ist der Bahnhof?", "In which direction is the train station?"),
            ("das", "Gepäck", "luggage", "Wo kann ich mein Gepäck abholen?", "Where can I pick up my luggage?"),
            ("der", "Bahnhof", "train station", "Der Bahnhof ist in der Stadtmitte.", "The train station is in the city center."),
        ],
    },
    # === KÖRPER & GESUNDHEIT ===
    {
        "category": "Körper & Gesundheit",
        "words": [
            ("der", "Kopf", "head", "Ich habe Kopfschmerzen.", "I have a headache."),
            ("der", "Bauch", "stomach/belly", "Mein Bauch tut weh.", "My stomach hurts."),
            ("der", "Rücken", "back", "Mein Rücken tut weh von der Arbeit.", "My back hurts from work."),
            ("der", "Hals", "throat/neck", "Ich habe Halsschmerzen.", "I have a sore throat."),
            ("der", "Zahn", "tooth", "Ich muss zum Zahnarzt, mein Zahn tut weh.", "I have to go to the dentist, my tooth hurts."),
            ("das", "Fieber", "fever", "Ich habe Fieber und bleibe zu Hause.", "I have a fever and stay at home."),
            ("die", "Erkältung", "cold (illness)", "Ich habe eine Erkältung.", "I have a cold."),
            ("das", "Medikament", "medicine/medication", "Ich nehme ein Medikament gegen Kopfschmerzen.", "I take medicine for headaches."),
            ("der", "Termin", "appointment", "Ich habe einen Termin beim Arzt.", "I have an appointment at the doctor."),
            ("das", "Krankenhaus", "hospital", "Das Krankenhaus ist nicht weit.", "The hospital is not far."),
            ("die", "Schmerzen", "pain", "Wo haben Sie Schmerzen?", "Where do you have pain?"),
            ("das", "Rezept", "prescription", "Der Arzt gibt mir ein Rezept.", "The doctor gives me a prescription."),
        ],
    },
    # === FAMILIE & MENSCHEN ===
    {
        "category": "Familie & Menschen",
        "words": [
            ("die", "Familie", "family", "Meine Familie wohnt in Jordanien.", "My family lives in Jordan."),
            ("die", "Eltern", "parents", "Meine Eltern kommen morgen.", "My parents come tomorrow."),
            ("die", "Mutter", "mother", "Meine Mutter kocht das beste Essen.", "My mother cooks the best food."),
            ("der", "Vater", "father", "Mein Vater arbeitet viel.", "My father works a lot."),
            ("der", "Bruder", "brother", "Mein Bruder wohnt in Berlin.", "My brother lives in Berlin."),
            ("die", "Schwester", "sister", "Meine Schwester studiert Medizin.", "My sister studies medicine."),
            ("der", "Sohn", "son", "Mein Sohn geht in die Schule.", "My son goes to school."),
            ("der", "Mann", "man/husband", "Der Mann arbeitet im Krankenhaus.", "The man works at the hospital."),
            ("die", "Frau", "woman/wife", "Die Frau spricht gut Deutsch.", "The woman speaks German well."),
            ("das", "Kind", "child", "Das Kind spielt im Garten.", "The child plays in the garden."),
            ("der", "Nachbar", "neighbor", "Mein Nachbar ist sehr nett.", "My neighbor is very nice."),
            ("der", "Kollege", "colleague", "Mein Kollege hilft mir bei der Arbeit.", "My colleague helps me at work."),
            ("der", "Chef", "boss", "Mein Chef spricht nur Deutsch.", "My boss speaks only German."),
        ],
    },
    # === ALLTAG (daily life essentials) ===
    {
        "category": "Alltag",
        "words": [
            ("das", "Geld", "money", "Ich habe nicht genug Geld.", "I don't have enough money."),
            ("der", "Preis", "price", "Der Preis ist zu hoch.", "The price is too high."),
            ("die", "Kasse", "checkout/cash register", "Bitte zahlen Sie an der Kasse.", "Please pay at the checkout."),
            ("die", "Sprache", "language", "Deutsch ist eine schöne Sprache.", "German is a beautiful language."),
            ("das", "Problem", "problem", "Kein Problem, ich helfe Ihnen.", "No problem, I'll help you."),
            ("die", "Frage", "question", "Ich habe eine Frage.", "I have a question."),
            ("die", "Antwort", "answer", "Die Antwort ist einfach.", "The answer is simple."),
            ("die", "Hilfe", "help", "Ich brauche Hilfe, bitte.", "I need help, please."),
            ("die", "Nummer", "number", "Was ist Ihre Telefonnummer?", "What is your phone number?"),
            ("die", "Adresse", "address", "Wie ist die Adresse vom Hotel?", "What is the address of the hotel?"),
            ("die", "Stunde", "hour", "Ich warte seit einer Stunde.", "I've been waiting for an hour."),
            ("die", "Woche", "week", "Nächste Woche fahre ich nach Berlin.", "Next week I'm going to Berlin."),
            ("der", "Monat", "month", "Ich bleibe einen Monat in Deutschland.", "I stay one month in Germany."),
            ("der", "Anfang", "beginning", "Am Anfang war Deutsch schwer.", "In the beginning German was hard."),
            ("das", "Ende", "end", "Am Ende verstehe ich mehr.", "In the end I understand more."),
            ("der", "Platz", "seat/place", "Ist dieser Platz frei?", "Is this seat free?"),
            ("die", "Entschuldigung", "excuse me/sorry", "Entschuldigung, wo ist die Apotheke?", "Excuse me, where is the pharmacy?"),
            ("das", "Beispiel", "example", "Können Sie mir ein Beispiel geben?", "Can you give me an example?"),
        ],
    },
]


class Command(BaseCommand):
    help = "Clean up vocabulary: remove useless words, add daily-life words with examples"

    def handle(self, *args, **options):
        # Step 1: Delete useless words
        deleted_words = 0
        for word_name in WORDS_TO_DELETE:
            count, _ = Word.objects.filter(word=word_name).delete()
            deleted_words += count

        self.stdout.write(f"Deleted {deleted_words} useless words")

        # Step 2: Delete empty/useless categories
        deleted_cats = 0
        for cat_name in CATEGORIES_TO_DELETE:
            try:
                cat = Category.objects.get(name=cat_name)
                remaining = Word.objects.filter(category=cat).count()
                if remaining == 0:
                    cat.delete()
                    deleted_cats += 1
                    self.stdout.write(f"  Deleted empty category: {cat_name}")
                else:
                    self.stdout.write(f"  Kept category {cat_name} ({remaining} words remain)")
            except Category.DoesNotExist:
                pass

        self.stdout.write(f"Deleted {deleted_cats} empty categories")

        # Step 3: Add new words
        created_words = 0
        created_cats = 0

        for group in NEW_WORDS:
            cat_name = group["category"]
            cat, cat_created = Category.objects.get_or_create(
                name=cat_name,
                defaults={"slug": cat_name.lower().replace(" & ", "-").replace(" ", "-")},
            )
            if cat_created:
                created_cats += 1

            for article, word, translation, example, example_trans in group["words"]:
                _, w_created = Word.objects.get_or_create(
                    article=article,
                    word=word,
                    defaults={
                        "translation": translation,
                        "category": cat,
                        "level": "A1",
                        "example_sentence": example,
                        "example_translation": example_trans,
                    },
                )
                if w_created:
                    created_words += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"\nDone! Deleted {deleted_words} words, {deleted_cats} categories. "
                f"Created {created_cats} new categories, {created_words} new words."
            )
        )

        # Final summary
        self.stdout.write("\n=== Final word counts ===")
        total = 0
        for cat in Category.objects.all():
            count = Word.objects.filter(category=cat).count()
            total += count
            self.stdout.write(f"  {cat.name:<25} {count} words")
        self.stdout.write(self.style.SUCCESS(f"\nTotal: {total} words across {Category.objects.count()} categories"))
