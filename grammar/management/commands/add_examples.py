from django.core.management.base import BaseCommand
from words.models import Word


EXAMPLES = {
    # === Alltag ===
    "Buch": ("Ich lese ein Buch am Abend.", "I read a book in the evening."),
    "Fußball": ("Am Wochenende spielen wir Fußball.", "On the weekend we play football."),
    "Hund": ("Mein Hund wartet zu Hause.", "My dog is waiting at home."),
    "Katze": ("Die Katze schläft auf dem Sofa.", "The cat sleeps on the sofa."),
    "Rucksack": ("Mein Rucksack ist im Bus.", "My backpack is on the bus."),
    "Sport": ("Ich mache dreimal pro Woche Sport.", "I do sports three times a week."),
    "Tasche": ("Meine Tasche ist sehr schwer heute.", "My bag is very heavy today."),

    # === General ===
    "Arbeit": ("Ich gehe jeden Tag zur Arbeit.", "I go to work every day."),
    "Bad": ("Das Bad ist neben dem Schlafzimmer.", "The bathroom is next to the bedroom."),
    "Balkon": ("Wir trinken Kaffee auf dem Balkon.", "We drink coffee on the balcony."),
    "Euro": ("Das kostet fünf Euro.", "That costs five euros."),
    "Flur": ("Die Schuhe stehen im Flur.", "The shoes are in the hallway."),
    "Freund": ("Mein Freund kommt aus Berlin.", "My friend comes from Berlin."),
    "Freunde": ("Ich treffe meine Freunde am Samstag.", "I meet my friends on Saturday."),
    "Freundin": ("Meine Freundin spricht gut Deutsch.", "My girlfriend speaks German well."),
    "Garten": ("Die Kinder spielen im Garten.", "The children play in the garden."),
    "Handy": ("Ich habe mein Handy vergessen.", "I forgot my phone."),
    "Hobby": ("Mein Hobby ist Kochen.", "My hobby is cooking."),
    "Job": ("Ich suche einen neuen Job.", "I'm looking for a new job."),
    "Kinder": ("Die Kinder gehen in die Schule.", "The children go to school."),
    "Musik": ("Ich höre gern Musik beim Kochen.", "I like listening to music while cooking."),
    "Tochter": ("Meine Tochter ist sechs Jahre alt.", "My daughter is six years old."),
    "Universität": ("Er studiert an der Universität.", "He studies at the university."),
    "Zimmer": ("Das Zimmer ist sauber und groß.", "The room is clean and big."),

    # === city ===
    "Apotheke": ("Die Apotheke ist neben dem Supermarkt.", "The pharmacy is next to the supermarket."),
    "Arztpraxis": ("Ich habe einen Termin in der Arztpraxis.", "I have an appointment at the doctor's office."),
    "Bank": ("Ich gehe zur Bank, ich brauche Geld.", "I go to the bank, I need money."),
    "Bibliothek": ("In der Bibliothek ist es ruhig.", "It's quiet in the library."),
    "Brücke": ("Wir gehen über die Brücke.", "We walk across the bridge."),
    "Bus": ("Der Bus kommt in fünf Minuten.", "The bus comes in five minutes."),
    "Bäckerei": ("Ich kaufe Brot in der Bäckerei.", "I buy bread at the bakery."),
    "Flughafen": ("Der Flughafen ist weit von hier.", "The airport is far from here."),
    "Haltestelle": ("Wo ist die nächste Haltestelle?", "Where is the nearest stop?"),
    "Kirche": ("Die Kirche ist am Marktplatz.", "The church is at the market square."),
    "Park": ("Ich gehe gern im Park spazieren.", "I like to walk in the park."),
    "Platz": ("Wir treffen uns am Platz.", "We meet at the square."),
    "Polizei": ("Rufen Sie die Polizei!", "Call the police!"),
    "Post": ("Ich bringe den Brief zur Post.", "I bring the letter to the post office."),
    "Schule": ("Mein Sohn geht in die Schule.", "My son goes to school."),
    "Stadt": ("Berlin ist eine große Stadt.", "Berlin is a big city."),
    "Straße": ("Die Straße ist heute sehr voll.", "The street is very full today."),
    "Supermarkt": ("Ich gehe zum Supermarkt einkaufen.", "I go shopping at the supermarket."),
    "Taxi": ("Wir nehmen ein Taxi zum Hotel.", "We take a taxi to the hotel."),
    "Zug": ("Der Zug fährt um acht Uhr ab.", "The train departs at eight o'clock."),

    # === clothes ===
    "Anzug": ("Er trägt einen Anzug bei der Arbeit.", "He wears a suit at work."),
    "Bluse": ("Die Bluse ist sehr schön.", "The blouse is very nice."),
    "Hemd": ("Ich brauche ein neues Hemd.", "I need a new shirt."),
    "Hose": ("Diese Hose ist zu lang.", "These pants are too long."),
    "Hut": ("Im Sommer trage ich einen Hut.", "In summer I wear a hat."),
    "Jacke": ("Nimm deine Jacke mit, es ist kalt.", "Take your jacket, it's cold."),
    "Kleidung": ("Ich kaufe Kleidung im Zentrum.", "I buy clothes in the center."),
    "Mantel": ("Im Winter brauche ich einen Mantel.", "In winter I need a coat."),
    "Mütze": ("Es ist kalt, zieh eine Mütze an.", "It's cold, put on a cap."),
    "Rock": ("Sie trägt einen roten Rock.", "She wears a red skirt."),
    "Schal": ("Der Schal ist warm und weich.", "The scarf is warm and soft."),
    "Schuh": ("Meine Schuhe sind nass vom Regen.", "My shoes are wet from the rain."),
    "Socke": ("Ich brauche neue Socken.", "I need new socks."),

    # === house ===
    "Badezimmer": ("Das Badezimmer ist frisch geputzt.", "The bathroom is freshly cleaned."),
    "Bett": ("Ich gehe früh ins Bett.", "I go to bed early."),
    "Decke": ("Die Decke ist weiß.", "The ceiling is white."),
    "Fenster": ("Mach bitte das Fenster auf.", "Please open the window."),
    "Haus": ("Unser Haus hat einen Garten.", "Our house has a garden."),
    "Küche": ("Ich koche in der Küche.", "I cook in the kitchen."),
    "Lampe": ("Die Lampe im Zimmer ist kaputt.", "The lamp in the room is broken."),
    "Schlafzimmer": ("Das Schlafzimmer ist ruhig.", "The bedroom is quiet."),
    "Schrank": ("Die Kleidung ist im Schrank.", "The clothes are in the closet."),
    "Spiegel": ("Der Spiegel hängt im Bad.", "The mirror hangs in the bathroom."),
    "Teppich": ("Der Teppich ist neu.", "The carpet is new."),
    "Tür": ("Bitte schließ die Tür.", "Please close the door."),
    "Wand": ("Das Bild hängt an der Wand.", "The picture hangs on the wall."),
    "Wohnung": ("Meine Wohnung ist in der Stadt.", "My apartment is in the city."),
    "Wohnzimmer": ("Wir sitzen im Wohnzimmer.", "We sit in the living room."),

    # === kitchen ===
    "Gabel": ("Ich brauche eine Gabel und ein Messer.", "I need a fork and a knife."),
    "Glas": ("Ein Glas Wasser, bitte.", "A glass of water, please."),
    "Herd": ("Der Herd ist noch heiß.", "The stove is still hot."),
    "Kühlschrank": ("Die Milch ist im Kühlschrank.", "The milk is in the fridge."),
    "Löffel": ("Für die Suppe brauche ich einen Löffel.", "For the soup I need a spoon."),
    "Messer": ("Das Messer ist sehr scharf.", "The knife is very sharp."),
    "Pfanne": ("Ich brate das Ei in der Pfanne.", "I fry the egg in the pan."),
    "Spüle": ("Die Teller sind in der Spüle.", "The plates are in the sink."),
    "Tasse": ("Eine Tasse Kaffee, bitte.", "A cup of coffee, please."),
    "Teller": ("Stell die Teller auf den Tisch.", "Put the plates on the table."),
    "Topf": ("Das Wasser kocht im Topf.", "The water is boiling in the pot."),

    # === living room ===
    "Fernseher": ("Am Abend schauen wir Fernseher.", "In the evening we watch TV."),
    "Sofa": ("Ich sitze gern auf dem Sofa.", "I like to sit on the sofa."),
    "Stuhl": ("Der Stuhl ist am Tisch.", "The chair is at the table."),
    "Tisch": ("Das Essen steht auf dem Tisch.", "The food is on the table."),
    "Uhr": ("Wie viel Uhr ist es?", "What time is it?"),

    # === professions ===
    "Arzt": ("Ich gehe morgen zum Arzt.", "I go to the doctor tomorrow."),
    "Bäcker": ("Der Bäcker fängt früh am Morgen an.", "The baker starts early in the morning."),
    "Friseur": ("Ich gehe zum Friseur, mein Haar ist lang.", "I go to the hairdresser, my hair is long."),
    "Ingenieur": ("Mein Bruder arbeitet als Ingenieur.", "My brother works as an engineer."),
    "Kellner": ("Der Kellner bringt die Speisekarte.", "The waiter brings the menu."),
    "Lehrer": ("Der Lehrer erklärt die Grammatik.", "The teacher explains the grammar."),
    "Polizist": ("Der Polizist steht an der Straße.", "The policeman stands on the street."),
    "Student": ("Ich bin Student an der Universität.", "I am a student at the university."),
    "Verkäufer": ("Der Verkäufer im Supermarkt ist nett.", "The salesman at the supermarket is nice."),

    # === time of day ===
    "Abend": ("Am Abend koche ich Abendessen.", "In the evening I cook dinner."),
    "Morgen": ("Am Morgen trinke ich immer Kaffee.", "In the morning I always drink coffee."),
    "Nachmittag": ("Am Nachmittag gehe ich einkaufen.", "In the afternoon I go shopping."),
    "Nacht": ("Gute Nacht, schlaf gut!", "Good night, sleep well!"),
    "Vormittag": ("Am Vormittag bin ich bei der Arbeit.", "In the late morning I am at work."),

    # === weather ===
    "Frühling": ("Im Frühling wird es wieder warm.", "In spring it gets warm again."),
    "Herbst": ("Im Herbst fallen die Blätter.", "In autumn the leaves fall."),
    "Regen": ("Nimm einen Schirm, es gibt Regen.", "Take an umbrella, there's rain."),
    "Schnee": ("Im Winter gibt es viel Schnee.", "In winter there is a lot of snow."),
    "Sommer": ("Im Sommer ist es heiß in Jordanien.", "In summer it's hot in Jordan."),
    "Sonne": ("Die Sonne scheint heute.", "The sun is shining today."),
    "Winter": ("Der Winter in Deutschland ist kalt.", "Winter in Germany is cold."),
    "Wolke": ("Heute sind viele Wolken am Himmel.", "Today there are many clouds in the sky."),
}


class Command(BaseCommand):
    help = "Add example sentences to words that don't have them"

    def handle(self, *args, **options):
        updated = 0
        not_found = []

        for word_name, (example_de, example_en) in EXAMPLES.items():
            try:
                word = Word.objects.filter(word=word_name, example_sentence="").first()
                if word:
                    word.example_sentence = example_de
                    word.example_translation = example_en
                    word.save()
                    updated += 1
                else:
                    existing = Word.objects.filter(word=word_name).first()
                    if existing and existing.example_sentence:
                        pass  # already has example
                    else:
                        not_found.append(word_name)
            except Exception as e:
                self.stdout.write(self.style.WARNING(f"Error on {word_name}: {e}"))

        remaining = Word.objects.filter(example_sentence="").count()

        self.stdout.write(self.style.SUCCESS(f"Updated {updated} words with examples."))
        if not_found:
            self.stdout.write(self.style.WARNING(f"Not found: {not_found}"))
        self.stdout.write(f"Words still without examples: {remaining}")
