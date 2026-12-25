from django.core.management.base import BaseCommand
from grammar.models import GrammarCategory, GrammarSubcategory, GrammarQuestion


GRAMMAR_DATA = [
    # === Original 7 categories (ensure they exist on all environments) ===
    {
        "category": "nominativ",
        "slug": "nominativ",
        "description": "Nominative case: the subject of the sentence (wer/was?).",
        "subcategories": [
            {
                "name": "simple",
                "slug": "simple",
                "description": "Basic nominative sentences",
                "questions": [
                    {
                        "english": "The man is tall",
                        "german": "Der Mann ist groß",
                        "alternatives": [],
                        "explanation": "In nominative, subject is 'der Mann'.",
                    },
                    {
                        "english": "The woman is nice",
                        "german": "Die Frau ist nett",
                        "alternatives": [],
                        "explanation": "Nominative feminine: die Frau.",
                    },
                    {
                        "english": "The child is small",
                        "german": "Das Kind ist klein",
                        "alternatives": [],
                        "explanation": "Nominative neutral: das Kind.",
                    },
                    {
                        "english": "A man reads a book",
                        "german": "Ein Mann liest ein Buch",
                        "alternatives": [],
                        "explanation": "Indefinite article nominative: ein Mann (subject).",
                    },
                    {
                        "english": "The teacher is friendly",
                        "german": "Der Lehrer ist freundlich",
                        "alternatives": [],
                        "explanation": "Nominative masculine: der Lehrer (subject).",
                    },
                ],
            },
        ],
    },
    {
        "category": "akkusativ",
        "slug": "akkusativ",
        "description": "Accusative case: the direct object of the sentence (wen/was?).",
        "subcategories": [
            {
                "name": "simple",
                "slug": "simple",
                "description": "Basic accusative sentences",
                "questions": [
                    {
                        "english": "I see the man",
                        "german": "Ich sehe den Mann",
                        "alternatives": [],
                        "explanation": "Accusative masculine: der -> den.",
                    },
                    {
                        "english": "She buys the bag",
                        "german": "Sie kauft die Tasche",
                        "alternatives": [],
                        "explanation": "Accusative feminine: die stays die.",
                    },
                    {
                        "english": "He reads the book",
                        "german": "Er liest das Buch",
                        "alternatives": [],
                        "explanation": "Accusative neutral: das stays das.",
                    },
                    {
                        "english": "I have a dog",
                        "german": "Ich habe einen Hund",
                        "alternatives": [],
                        "explanation": "Accusative masculine indefinite: ein -> einen.",
                    },
                    {
                        "english": "We drink the water",
                        "german": "Wir trinken das Wasser",
                        "alternatives": [],
                        "explanation": "Accusative neutral: das Wasser (no change).",
                    },
                ],
            },
        ],
    },
    {
        "category": "dativ",
        "slug": "dativ",
        "description": "Dative case: the indirect object (wem?).",
        "subcategories": [
            {
                "name": "simple",
                "slug": "simple",
                "description": "Basic dative sentences",
                "questions": [
                    {
                        "english": "I give the man a book",
                        "german": "Ich gebe dem Mann ein Buch",
                        "alternatives": [],
                        "explanation": "Dative masculine: der -> dem.",
                    },
                    {
                        "english": "She helps the woman",
                        "german": "Sie hilft der Frau",
                        "alternatives": [],
                        "explanation": "Dative feminine: die -> der. helfen takes dative.",
                    },
                    {
                        "english": "He gives the child a toy",
                        "german": "Er gibt dem Kind ein Spielzeug",
                        "alternatives": [],
                        "explanation": "Dative neutral: das -> dem.",
                    },
                    {
                        "english": "I write my friend a letter",
                        "german": "Ich schreibe meinem Freund einen Brief",
                        "alternatives": [],
                        "explanation": "Dative masculine possessive: mein -> meinem.",
                    },
                    {
                        "english": "The food tastes good",
                        "german": "Das Essen schmeckt gut",
                        "alternatives": ["Das Essen schmeckt mir gut"],
                        "explanation": "schmecken can take optional dative (mir = to me).",
                    },
                ],
            },
        ],
    },
    {
        "category": "w-frage",
        "slug": "w-frage",
        "description": "W-questions: Wer, Was, Wo, Wann, Warum, Wie, etc.",
        "subcategories": [
            {
                "name": "basic w-questions",
                "slug": "basic-w-questions",
                "description": "Common W-question patterns",
                "questions": [
                    {
                        "english": "Where is the train station?",
                        "german": "Wo ist der Bahnhof?",
                        "alternatives": [],
                        "explanation": "Wo = where. W-word + verb + subject.",
                    },
                    {
                        "english": "What is your name?",
                        "german": "Wie heißen Sie?",
                        "alternatives": ["Wie heißt du?"],
                        "explanation": "Wie = how. 'Wie heißen Sie?' is formal.",
                    },
                    {
                        "english": "When do you come?",
                        "german": "Wann kommst du?",
                        "alternatives": ["Wann kommen Sie?"],
                        "explanation": "Wann = when.",
                    },
                    {
                        "english": "Who is that?",
                        "german": "Wer ist das?",
                        "alternatives": [],
                        "explanation": "Wer = who (nominative).",
                    },
                ],
            },
        ],
    },
    {
        "category": "frage",
        "slug": "frage",
        "description": "Yes/No questions: verb comes first.",
        "subcategories": [
            {
                "name": "ja-nein Fragen",
                "slug": "ja-nein-fragen",
                "description": "Questions that can be answered with yes or no",
                "questions": [
                    {
                        "english": "Do you speak German?",
                        "german": "Sprechen Sie Deutsch?",
                        "alternatives": ["Sprichst du Deutsch?"],
                        "explanation": "Yes/No question: verb first.",
                    },
                    {
                        "english": "Is that your car?",
                        "german": "Ist das Ihr Auto?",
                        "alternatives": ["Ist das dein Auto?"],
                        "explanation": "Verb first: Ist + subject.",
                    },
                    {
                        "english": "Are you hungry?",
                        "german": "Hast du Hunger?",
                        "alternatives": ["Haben Sie Hunger?", "Bist du hungrig?"],
                        "explanation": "Verb first. Hunger haben = to be hungry.",
                    },
                    {
                        "english": "Do you have time?",
                        "german": "Hast du Zeit?",
                        "alternatives": ["Haben Sie Zeit?"],
                        "explanation": "Verb first: Hast + du.",
                    },
                    {
                        "english": "Is the store open?",
                        "german": "Ist der Laden geöffnet?",
                        "alternatives": ["Ist der Laden offen?", "Hat der Laden geöffnet?"],
                        "explanation": "Verb first for yes/no question.",
                    },
                ],
            },
        ],
    },
    {
        "category": "trennbare_verben",
        "slug": "trennbare_verben",
        "description": "Separable verbs: prefix goes to end (aufstehen, anfangen, einkaufen, etc.).",
        "subcategories": [
            {
                "name": "alltag",
                "slug": "alltag",
                "description": "Separable verbs in daily life",
                "questions": [
                    {
                        "english": "I wake up at six",
                        "german": "Ich wache um sechs Uhr auf",
                        "alternatives": [],
                        "explanation": "aufwachen: wache...auf. Prefix goes to end.",
                    },
                    {
                        "english": "She turns on the light",
                        "german": "Sie macht das Licht an",
                        "alternatives": [],
                        "explanation": "anmachen: macht...an. Prefix goes to end.",
                    },
                    {
                        "english": "He picks up his friend",
                        "german": "Er holt seinen Freund ab",
                        "alternatives": [],
                        "explanation": "abholen: holt...ab. Prefix goes to end.",
                    },
                    {
                        "english": "We start at nine o'clock",
                        "german": "Wir fangen um neun Uhr an",
                        "alternatives": [],
                        "explanation": "anfangen: fangen...an. Prefix goes to end.",
                    },
                    {
                        "english": "I bring my jacket along",
                        "german": "Ich bringe meine Jacke mit",
                        "alternatives": [],
                        "explanation": "mitbringen: bringe...mit. Prefix goes to end.",
                    },
                ],
            },
        ],
    },
    {
        "category": "modalverben",
        "slug": "modalverben",
        "description": "Modal verbs: können, müssen, wollen, sollen, dürfen, möchten.",
        "subcategories": [
            {
                "name": "basic modal",
                "slug": "basic-modal",
                "description": "Modal verbs in present tense",
                "questions": [
                    {
                        "english": "I can swim",
                        "german": "Ich kann schwimmen",
                        "alternatives": [],
                        "explanation": "können: ich kann. Infinitive (schwimmen) at end.",
                    },
                    {
                        "english": "You must go now",
                        "german": "Du musst jetzt gehen",
                        "alternatives": [],
                        "explanation": "müssen: du musst. Infinitive (gehen) at end.",
                    },
                    {
                        "english": "She wants to eat",
                        "german": "Sie will essen",
                        "alternatives": ["Sie möchte essen"],
                        "explanation": "wollen: sie will. möchten: sie möchte (more polite).",
                    },
                    {
                        "english": "May I go?",
                        "german": "Darf ich gehen?",
                        "alternatives": [],
                        "explanation": "dürfen: ich darf. Question: modal first.",
                    },
                    {
                        "english": "You should sleep more",
                        "german": "Du sollst mehr schlafen",
                        "alternatives": ["Du solltest mehr schlafen"],
                        "explanation": "sollen: du sollst. solltest = should (Konj. II, softer).",
                    },
                ],
            },
        ],
    },
    # === 13 new categories ===
    {
        "category": "Perfekt",
        "slug": "perfekt",
        "description": "Past tense using haben/sein + Partizip II. Used for completed actions in the past.",
        "subcategories": [
            {
                "name": "mit haben",
                "slug": "mit-haben",
                "description": "Perfekt with haben for most verbs",
                "questions": [
                    {
                        "english": "I bought a coffee at the airport.",
                        "german": "Ich habe einen Kaffee am Flughafen gekauft.",
                        "alternatives": ["Ich habe am Flughafen einen Kaffee gekauft."],
                        "explanation": "kaufen -> gekauft. Regular verb: ge- + stem + -t. 'kaufen' uses haben.",
                    },
                    {
                        "english": "She cooked dinner yesterday.",
                        "german": "Sie hat gestern Abendessen gekocht.",
                        "alternatives": ["Gestern hat sie Abendessen gekocht."],
                        "explanation": "kochen -> gekocht. Regular verb with haben.",
                    },
                    {
                        "english": "We watched a movie.",
                        "german": "Wir haben einen Film geschaut.",
                        "alternatives": ["Wir haben einen Film gesehen."],
                        "explanation": "schauen -> geschaut (regular). sehen -> gesehen (irregular). Both use haben.",
                    },
                    {
                        "english": "He called the doctor.",
                        "german": "Er hat den Arzt angerufen.",
                        "alternatives": [],
                        "explanation": "anrufen -> angerufen. Trennbar verb: prefix stays, ge- goes between. Uses haben.",
                    },
                    {
                        "english": "I have eaten at the restaurant.",
                        "german": "Ich habe im Restaurant gegessen.",
                        "alternatives": [],
                        "explanation": "essen -> gegessen. Irregular verb with haben.",
                    },
                ],
            },
            {
                "name": "mit sein",
                "slug": "mit-sein",
                "description": "Perfekt with sein for movement/change-of-state verbs",
                "questions": [
                    {
                        "english": "I went to Berlin.",
                        "german": "Ich bin nach Berlin gefahren.",
                        "alternatives": ["Ich bin nach Berlin gegangen."],
                        "explanation": "fahren -> gefahren (by vehicle), gehen -> gegangen (on foot). Movement verbs use sein.",
                    },
                    {
                        "english": "She flew to Germany.",
                        "german": "Sie ist nach Deutschland geflogen.",
                        "alternatives": [],
                        "explanation": "fliegen -> geflogen. Movement verb -> uses sein.",
                    },
                    {
                        "english": "The children came home quickly.",
                        "german": "Die Kinder sind schnell nach Hause gekommen.",
                        "alternatives": [],
                        "explanation": "kommen -> gekommen. Movement verb -> uses sein.",
                    },
                    {
                        "english": "He fell off the bicycle.",
                        "german": "Er ist vom Fahrrad gefallen.",
                        "alternatives": ["Er ist von dem Fahrrad gefallen."],
                        "explanation": "fallen -> gefallen. Change-of-state verb -> uses sein. vom = von + dem.",
                    },
                    {
                        "english": "We stayed at the hotel.",
                        "german": "Wir sind im Hotel geblieben.",
                        "alternatives": ["Wir sind in dem Hotel geblieben."],
                        "explanation": "bleiben -> geblieben. Exception: not movement, but uses sein.",
                    },
                ],
            },
        ],
    },
    {
        "category": "Präteritum",
        "slug": "praeteritum",
        "description": "Simple past tense, mainly used with haben, sein, and modal verbs in spoken German.",
        "subcategories": [
            {
                "name": "haben und sein",
                "slug": "haben-und-sein",
                "description": "Präteritum forms of haben and sein",
                "questions": [
                    {
                        "english": "I was tired yesterday.",
                        "german": "Ich war gestern müde.",
                        "alternatives": [],
                        "explanation": "sein -> war (ich/er/es/sie). Präteritum of sein.",
                    },
                    {
                        "english": "We had no time.",
                        "german": "Wir hatten keine Zeit.",
                        "alternatives": [],
                        "explanation": "haben -> hatten (wir/sie/Sie). Präteritum of haben.",
                    },
                    {
                        "english": "The weather was cold.",
                        "german": "Das Wetter war kalt.",
                        "alternatives": ["Es war kalt."],
                        "explanation": "sein -> war. Used in everyday speech for describing past states.",
                    },
                    {
                        "english": "She had a headache.",
                        "german": "Sie hatte Kopfschmerzen.",
                        "alternatives": [],
                        "explanation": "haben -> hatte (er/sie/es). Präteritum of haben.",
                    },
                    {
                        "english": "Were you at home?",
                        "german": "Warst du zu Hause?",
                        "alternatives": ["Wart ihr zu Hause?"],
                        "explanation": "sein -> warst (du). Question form in Präteritum.",
                    },
                ],
            },
        ],
    },
    {
        "category": "Negation",
        "slug": "negation",
        "description": "Negating sentences with nicht and kein/keine.",
        "subcategories": [
            {
                "name": "nicht und kein",
                "slug": "nicht-und-kein",
                "description": "Using nicht for verbs/adjectives, kein for nouns with ein/eine",
                "questions": [
                    {
                        "english": "I don't have money.",
                        "german": "Ich habe kein Geld.",
                        "alternatives": [],
                        "explanation": "'kein' replaces the indefinite article. Geld (no article) -> kein Geld.",
                    },
                    {
                        "english": "She is not hungry.",
                        "german": "Sie ist nicht hungrig.",
                        "alternatives": ["Sie hat keinen Hunger."],
                        "explanation": "'nicht' negates adjectives. Alternative uses 'kein' with the noun Hunger.",
                    },
                    {
                        "english": "I don't understand you.",
                        "german": "Ich verstehe dich nicht.",
                        "alternatives": ["Ich verstehe Sie nicht."],
                        "explanation": "'nicht' comes after the object to negate the verb.",
                    },
                    {
                        "english": "We don't have a car.",
                        "german": "Wir haben kein Auto.",
                        "alternatives": [],
                        "explanation": "'kein' replaces 'ein'. ein Auto -> kein Auto.",
                    },
                    {
                        "english": "The restaurant is not open today.",
                        "german": "Das Restaurant ist heute nicht geöffnet.",
                        "alternatives": ["Das Restaurant hat heute nicht geöffnet."],
                        "explanation": "'nicht' negates the adjective/participle 'geöffnet'.",
                    },
                ],
            },
        ],
    },
    {
        "category": "Konjunktionen",
        "slug": "konjunktionen",
        "description": "Conjunctions: weil, denn, dass, ob, wenn, aber, und, oder, umzu, damit.",
        "subcategories": [
            {
                "name": "weil und denn",
                "slug": "weil-und-denn",
                "description": "Because - weil sends verb to end, denn keeps normal word order",
                "questions": [
                    {
                        "english": "I'm not coming because I am sick.",
                        "german": "Ich komme nicht, weil ich krank bin.",
                        "alternatives": ["Ich komme nicht, denn ich bin krank."],
                        "explanation": "weil -> verb (bin) goes to end. denn -> normal word order (ich bin).",
                    },
                    {
                        "english": "He stays at home because it is raining.",
                        "german": "Er bleibt zu Hause, weil es regnet.",
                        "alternatives": ["Er bleibt zu Hause, denn es regnet."],
                        "explanation": "weil -> verb at end. denn -> verb stays in position 2.",
                    },
                    {
                        "english": "I learn German because I want to live in Germany.",
                        "german": "Ich lerne Deutsch, weil ich in Deutschland leben will.",
                        "alternatives": ["Ich lerne Deutsch, denn ich will in Deutschland leben."],
                        "explanation": "With weil: modal 'will' goes to end. With denn: normal order.",
                    },
                ],
            },
            {
                "name": "dass und ob",
                "slug": "dass-und-ob",
                "description": "dass (that) and ob (whether/if) - verb goes to end",
                "questions": [
                    {
                        "english": "I think that you are right.",
                        "german": "Ich denke, dass du recht hast.",
                        "alternatives": ["Ich glaube, dass du recht hast."],
                        "explanation": "dass = that. Verb 'hast' moves to end of clause.",
                    },
                    {
                        "english": "I don't know if he is coming.",
                        "german": "Ich weiß nicht, ob er kommt.",
                        "alternatives": [],
                        "explanation": "ob = if/whether. Used for yes/no uncertainty. Verb 'kommt' at end.",
                    },
                ],
            },
        ],
    },
    {
        "category": "Präpositionen",
        "slug": "praepositionen",
        "description": "Prepositions with Akkusativ, Dativ, or Wechselpräpositionen (two-way).",
        "subcategories": [
            {
                "name": "Ort und Richtung",
                "slug": "ort-und-richtung",
                "description": "Prepositions for location and direction",
                "questions": [
                    {
                        "english": "I go to the supermarket.",
                        "german": "Ich gehe in den Supermarkt.",
                        "alternatives": ["Ich gehe zum Supermarkt."],
                        "explanation": "Direction -> Akkusativ: in + den. 'zum' = zu + dem (Dativ shortcut for going to).",
                    },
                    {
                        "english": "The book is on the table.",
                        "german": "Das Buch ist auf dem Tisch.",
                        "alternatives": ["Das Buch liegt auf dem Tisch."],
                        "explanation": "Location (wo?) -> Dativ: auf + dem.",
                    },
                    {
                        "english": "I come from Jordan.",
                        "german": "Ich komme aus Jordanien.",
                        "alternatives": [],
                        "explanation": "'aus' for origin/country. Always takes Dativ.",
                    },
                    {
                        "english": "She drives to Amman.",
                        "german": "Sie fährt nach Amman.",
                        "alternatives": [],
                        "explanation": "'nach' for cities and countries without article. Always Dativ.",
                    },
                    {
                        "english": "He is at the doctor.",
                        "german": "Er ist beim Arzt.",
                        "alternatives": ["Er ist bei dem Arzt."],
                        "explanation": "'bei' = at/near. Always Dativ. beim = bei + dem.",
                    },
                ],
            },
        ],
    },
    {
        "category": "Possessivpronomen",
        "slug": "possessivpronomen",
        "description": "Possessive pronouns: mein, dein, sein, ihr, unser, euer, ihr.",
        "subcategories": [
            {
                "name": "Besitz ausdrücken",
                "slug": "besitz-ausdruecken",
                "description": "Expressing possession in different cases",
                "questions": [
                    {
                        "english": "My car is new.",
                        "german": "Mein Auto ist neu.",
                        "alternatives": [],
                        "explanation": "Auto = das (neutral) -> Mein (no ending in Nominativ neutral).",
                    },
                    {
                        "english": "I visit my mother.",
                        "german": "Ich besuche meine Mutter.",
                        "alternatives": [],
                        "explanation": "Mutter = die (feminine) -> meine (Akkusativ = Nominativ for feminine).",
                    },
                    {
                        "english": "He gives his friend the key.",
                        "german": "Er gibt seinem Freund den Schlüssel.",
                        "alternatives": [],
                        "explanation": "Freund = der (masculine) -> seinem (Dativ: sein + em).",
                    },
                    {
                        "english": "Our house is big.",
                        "german": "Unser Haus ist groß.",
                        "alternatives": [],
                        "explanation": "Haus = das (neutral) -> Unser (no ending in Nominativ neutral).",
                    },
                    {
                        "english": "Where is your bag?",
                        "german": "Wo ist deine Tasche?",
                        "alternatives": ["Wo ist Ihre Tasche?"],
                        "explanation": "Tasche = die (feminine) -> deine (informal) / Ihre (formal).",
                    },
                ],
            },
        ],
    },
    {
        "category": "Reflexive Verben",
        "slug": "reflexive-verben",
        "description": "Verbs where the subject and object are the same person (sich waschen, sich freuen, etc.).",
        "subcategories": [
            {
                "name": "Akkusativ reflexiv",
                "slug": "akkusativ-reflexiv",
                "description": "Reflexive verbs with Akkusativ pronouns (mich, dich, sich...)",
                "questions": [
                    {
                        "english": "I shower every morning.",
                        "german": "Ich dusche mich jeden Morgen.",
                        "alternatives": [],
                        "explanation": "sich duschen: ich -> mich. Reflexive pronoun in Akkusativ.",
                    },
                    {
                        "english": "She is interested in German.",
                        "german": "Sie interessiert sich für Deutsch.",
                        "alternatives": [],
                        "explanation": "sich interessieren für + Akk. sie -> sich.",
                    },
                    {
                        "english": "He remembers his friend.",
                        "german": "Er erinnert sich an seinen Freund.",
                        "alternatives": [],
                        "explanation": "sich erinnern an + Akk. er -> sich.",
                    },
                    {
                        "english": "We are getting used to the life in Germany.",
                        "german": "Wir gewöhnen uns an das Leben in Deutschland.",
                        "alternatives": [],
                        "explanation": "sich gewöhnen an + Akk. wir -> uns.",
                    },
                    {
                        "english": "I am preparing for the exam.",
                        "german": "Ich bereite mich auf die Prüfung vor.",
                        "alternatives": ["Ich bereite mich auf das Examen vor."],
                        "explanation": "sich vorbereiten auf + Akk. Trennbar: 'vor' separates. ich -> mich.",
                    },
                ],
            },
        ],
    },
    {
        "category": "Adjektivdeklination",
        "slug": "adjektivdeklination",
        "description": "Adjective endings change based on the article (der/ein/no article) and case.",
        "subcategories": [
            {
                "name": "mit bestimmtem Artikel",
                "slug": "mit-bestimmtem-artikel",
                "description": "Adjective endings after der/die/das",
                "questions": [
                    {
                        "english": "The old man reads a book.",
                        "german": "Der alte Mann liest ein Buch.",
                        "alternatives": [],
                        "explanation": "After 'der' (Nom. masc.) -> adjective ending is -e: alt -> alte.",
                    },
                    {
                        "english": "I see the small child.",
                        "german": "Ich sehe das kleine Kind.",
                        "alternatives": [],
                        "explanation": "After 'das' (Akk. neutral) -> adjective ending is -e: klein -> kleine.",
                    },
                    {
                        "english": "She helps the new student.",
                        "german": "Sie hilft dem neuen Studenten.",
                        "alternatives": ["Sie hilft dem neuen Schüler."],
                        "explanation": "After 'dem' (Dat. masc.) -> adjective ending is -en: neu -> neuen.",
                    },
                    {
                        "english": "The cold water is refreshing.",
                        "german": "Das kalte Wasser ist erfrischend.",
                        "alternatives": [],
                        "explanation": "After 'das' (Nom. neutral) -> adjective ending is -e: kalt -> kalte.",
                    },
                    {
                        "english": "I like the beautiful city.",
                        "german": "Ich mag die schöne Stadt.",
                        "alternatives": ["Die schöne Stadt gefällt mir."],
                        "explanation": "After 'die' (Akk. fem.) -> adjective ending is -e: schön -> schöne.",
                    },
                ],
            },
        ],
    },
    {
        "category": "Imperativ",
        "slug": "imperativ",
        "description": "Giving commands or instructions in du, ihr, and Sie forms.",
        "subcategories": [
            {
                "name": "Befehle geben",
                "slug": "befehle-geben",
                "description": "Forming commands in different politeness levels",
                "questions": [
                    {
                        "english": "Please open the window! (informal, du)",
                        "german": "Mach bitte das Fenster auf!",
                        "alternatives": ["Öffne bitte das Fenster!"],
                        "explanation": "du-form: verb stem only. aufmachen -> Mach...auf! öffnen -> Öffne!",
                    },
                    {
                        "english": "Please wait here! (formal, Sie)",
                        "german": "Warten Sie bitte hier!",
                        "alternatives": [],
                        "explanation": "Sie-form: infinitive + Sie. warten -> Warten Sie!",
                    },
                    {
                        "english": "Speak louder! (informal, du)",
                        "german": "Sprich lauter!",
                        "alternatives": [],
                        "explanation": "sprechen -> Sprich! Stem-vowel change e->i in du-Imperativ.",
                    },
                    {
                        "english": "Come here, please! (informal, ihr)",
                        "german": "Kommt bitte her!",
                        "alternatives": ["Kommt bitte hierher!"],
                        "explanation": "ihr-form: same as ihr-conjugation without 'ihr'. kommen -> Kommt!",
                    },
                    {
                        "english": "Please sit down! (formal, Sie)",
                        "german": "Setzen Sie sich bitte!",
                        "alternatives": ["Bitte setzen Sie sich!", "Nehmen Sie bitte Platz!"],
                        "explanation": "Reflexive Imperativ: sich setzen -> Setzen Sie sich!",
                    },
                ],
            },
        ],
    },
    {
        "category": "Relativsätze",
        "slug": "relativsaetze",
        "description": "Relative clauses using der/die/das/dem/den to connect sentences (who, which, that).",
        "subcategories": [
            {
                "name": "Nominativ und Akkusativ",
                "slug": "nominativ-und-akkusativ",
                "description": "Relative clauses where the relative pronoun is subject or object",
                "questions": [
                    {
                        "english": "The man who lives next door is nice.",
                        "german": "Der Mann, der nebenan wohnt, ist nett.",
                        "alternatives": [],
                        "explanation": "Nominativ: 'der Mann' is subject in relative clause -> 'der'. Verb at end.",
                    },
                    {
                        "english": "The coffee that my mother makes is the best.",
                        "german": "Der Kaffee, den meine Mutter kocht, ist am besten.",
                        "alternatives": ["Der Kaffee, den meine Mutter macht, ist am besten."],
                        "explanation": "Akkusativ: 'der Kaffee' is object in relative clause -> 'den'.",
                    },
                    {
                        "english": "The woman who works here is my teacher.",
                        "german": "Die Frau, die hier arbeitet, ist meine Lehrerin.",
                        "alternatives": [],
                        "explanation": "Nominativ feminine: 'die Frau' is subject -> 'die'. Verb at end.",
                    },
                    {
                        "english": "The book that I am reading is interesting.",
                        "german": "Das Buch, das ich lese, ist interessant.",
                        "alternatives": [],
                        "explanation": "Akkusativ neutral: 'das Buch' is object -> 'das'. Verb at end.",
                    },
                    {
                        "english": "The teacher who I asked did not answer me.",
                        "german": "Der Lehrer, den ich gefragt habe, hat mir nicht geantwortet.",
                        "alternatives": [],
                        "explanation": "Akkusativ: 'der Lehrer' is object of 'fragen' -> 'den'. Perfekt in relative clause.",
                    },
                ],
            },
        ],
    },
    {
        "category": "Konjunktiv II",
        "slug": "konjunktiv-ii",
        "description": "Subjunctive mood for wishes, polite requests, and hypothetical situations.",
        "subcategories": [
            {
                "name": "Wünsche und Höflichkeit",
                "slug": "wuensche-und-hoeflichkeit",
                "description": "Wishes with wäre/hätte and polite requests with könnte/würde",
                "questions": [
                    {
                        "english": "I would like a coffee, please.",
                        "german": "Ich hätte gern einen Kaffee, bitte.",
                        "alternatives": ["Ich möchte einen Kaffee, bitte.", "Ich würde gern einen Kaffee nehmen."],
                        "explanation": "hätte gern = polite way to order. hätte = Konjunktiv II of haben.",
                    },
                    {
                        "english": "Could you help me?",
                        "german": "Könnten Sie mir helfen?",
                        "alternatives": ["Könntest du mir helfen?"],
                        "explanation": "könnten = Konjunktiv II of können. Very polite request.",
                    },
                    {
                        "english": "If I had time, I would travel to Germany.",
                        "german": "Wenn ich Zeit hätte, würde ich nach Deutschland reisen.",
                        "alternatives": [],
                        "explanation": "hätte = had (hypothetical). würde + infinitive = would + verb.",
                    },
                    {
                        "english": "If I were a doctor, I could help people.",
                        "german": "Wenn ich Arzt wäre, könnte ich Menschen helfen.",
                        "alternatives": ["Wäre ich Arzt, könnte ich Menschen helfen."],
                        "explanation": "wäre = Konj. II of sein. könnte = Konj. II of können.",
                    },
                    {
                        "english": "I wish I could speak German better.",
                        "german": "Ich wünschte, ich könnte besser Deutsch sprechen.",
                        "alternatives": [],
                        "explanation": "wünschte = wished. könnte = could (hypothetical).",
                    },
                ],
            },
        ],
    },
    {
        "category": "Komparativ und Superlativ",
        "slug": "komparativ-und-superlativ",
        "description": "Comparing things: comparative (-er + als) and superlative (am -sten / der/die/das -ste).",
        "subcategories": [
            {
                "name": "Vergleiche",
                "slug": "vergleiche",
                "description": "Making comparisons with adjectives",
                "questions": [
                    {
                        "english": "My house is bigger than your house.",
                        "german": "Mein Haus ist größer als dein Haus.",
                        "alternatives": [],
                        "explanation": "groß -> größer (Umlaut + er). 'als' = than.",
                    },
                    {
                        "english": "This is the fastest train.",
                        "german": "Das ist der schnellste Zug.",
                        "alternatives": [],
                        "explanation": "Superlative before noun: der/die/das + adj-ste. schnell -> schnellste.",
                    },
                    {
                        "english": "He works best in the morning.",
                        "german": "Er arbeitet am besten am Morgen.",
                        "alternatives": ["Am Morgen arbeitet er am besten."],
                        "explanation": "Superlative with verb: am + adj-sten. gut -> am besten (irregular).",
                    },
                    {
                        "english": "The hotel is closer than the restaurant.",
                        "german": "Das Hotel ist näher als das Restaurant.",
                        "alternatives": [],
                        "explanation": "nah -> näher (irregular comparative with Umlaut). 'als' = than.",
                    },
                    {
                        "english": "German is harder than English, but Chinese is the hardest.",
                        "german": "Deutsch ist schwerer als Englisch, aber Chinesisch ist am schwersten.",
                        "alternatives": [],
                        "explanation": "schwer -> schwerer (comparative) -> am schwersten (superlative).",
                    },
                ],
            },
        ],
    },
    {
        "category": "Passiv",
        "slug": "passiv",
        "description": "Passive voice: werden + Partizip II. Focus on what happens, not who does it.",
        "subcategories": [
            {
                "name": "Vorgangspassiv",
                "slug": "vorgangspassiv",
                "description": "Process passive in present and past",
                "questions": [
                    {
                        "english": "The coffee is made in the kitchen.",
                        "german": "Der Kaffee wird in der Küche gemacht.",
                        "alternatives": [],
                        "explanation": "Present passive: werden + Partizip II. machen -> gemacht.",
                    },
                    {
                        "english": "The house was built in 1996.",
                        "german": "Das Haus wurde 1996 gebaut.",
                        "alternatives": [],
                        "explanation": "Past passive: wurde + Partizip II. bauen -> gebaut.",
                    },
                    {
                        "english": "The children were brought to school.",
                        "german": "Die Kinder wurden zur Schule gebracht.",
                        "alternatives": [],
                        "explanation": "Past passive plural: wurden + Partizip II. bringen -> gebracht.",
                    },
                    {
                        "english": "German is spoken here.",
                        "german": "Hier wird Deutsch gesprochen.",
                        "alternatives": [],
                        "explanation": "Present passive: wird + gesprochen. sprechen -> gesprochen.",
                    },
                    {
                        "english": "The patient was examined by the doctor.",
                        "german": "Der Patient wurde vom Arzt untersucht.",
                        "alternatives": ["Der Patient wurde von dem Arzt untersucht."],
                        "explanation": "Past passive with agent: von + Dativ. vom = von + dem.",
                    },
                ],
            },
        ],
    },
]


class Command(BaseCommand):
    help = "Load all 13 new grammar categories with questions"

    def handle(self, *args, **options):
        created_cats = 0
        created_subs = 0
        created_qs = 0

        for data in GRAMMAR_DATA:
            cat, cat_created = GrammarCategory.objects.get_or_create(
                slug=data["slug"],
                defaults={
                    "name": data["category"],
                    "description": data["description"],
                },
            )
            if cat_created:
                created_cats += 1
                self.stdout.write(f"  + Category: {cat.name}")
            else:
                self.stdout.write(f"  = Category exists: {cat.name}")

            for sub_data in data["subcategories"]:
                sub, sub_created = GrammarSubcategory.objects.get_or_create(
                    slug=sub_data["slug"],
                    grammar_category=cat,
                    defaults={
                        "name": sub_data["name"],
                        "description": sub_data["description"],
                    },
                )
                if sub_created:
                    created_subs += 1

                for q_data in sub_data["questions"]:
                    _, q_created = GrammarQuestion.objects.get_or_create(
                        english_sentence=q_data["english"],
                        grammar_category=cat,
                        defaults={
                            "german_answer": q_data["german"],
                            "alternative_answers": q_data["alternatives"],
                            "grammar_subcategory": sub,
                            "explanation": q_data["explanation"],
                        },
                    )
                    if q_created:
                        created_qs += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"\nDone! Created {created_cats} categories, "
                f"{created_subs} subcategories, {created_qs} questions."
            )
        )
        self.stdout.write(
            f"Total now: {GrammarCategory.objects.count()} categories, "
            f"{GrammarQuestion.objects.count()} questions."
        )
