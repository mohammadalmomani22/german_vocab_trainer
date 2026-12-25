from django.core.management.base import BaseCommand
from grammar.models import GrammarCategory, GrammarSubcategory, GrammarQuestion


EXTRA_QUESTIONS = {
    "perfekt": {
        "new_subcategories": [
            {
                "name": "untrennbar und besonders",
                "slug": "untrennbar-und-besonders",
                "description": "Perfekt with inseparable prefixes (be-, ver-, er-, ent-, ge-, zer-) and special verbs",
            },
        ],
        "questions": [
            # mit haben - more irregular verbs
            {
                "english": "I drank coffee this morning.",
                "german": "Ich habe heute Morgen Kaffee getrunken.",
                "alternatives": [],
                "explanation": "trinken -> getrunken. Irregular verb with haben.",
                "sub_slug": "mit-haben",
            },
            {
                "english": "She read the newspaper.",
                "german": "Sie hat die Zeitung gelesen.",
                "alternatives": [],
                "explanation": "lesen -> gelesen. Irregular verb with haben.",
                "sub_slug": "mit-haben",
            },
            {
                "english": "We wrote an email.",
                "german": "Wir haben eine E-Mail geschrieben.",
                "alternatives": [],
                "explanation": "schreiben -> geschrieben. Irregular verb with haben.",
                "sub_slug": "mit-haben",
            },
            {
                "english": "He found his keys.",
                "german": "Er hat seine Schlüssel gefunden.",
                "alternatives": [],
                "explanation": "finden -> gefunden. Irregular verb with haben.",
                "sub_slug": "mit-haben",
            },
            {
                "english": "I took the bus.",
                "german": "Ich habe den Bus genommen.",
                "alternatives": [],
                "explanation": "nehmen -> genommen. Irregular verb with haben.",
                "sub_slug": "mit-haben",
            },
            {
                "english": "Have you already paid?",
                "german": "Hast du schon bezahlt?",
                "alternatives": ["Haben Sie schon bezahlt?"],
                "explanation": "bezahlen -> bezahlt. Prefix be- -> NO ge-! Question form in Perfekt.",
                "sub_slug": "untrennbar-und-besonders",
            },
            {
                "english": "I understood everything.",
                "german": "Ich habe alles verstanden.",
                "alternatives": [],
                "explanation": "verstehen -> verstanden. Prefix ver- -> NO ge-!",
                "sub_slug": "untrennbar-und-besonders",
            },
            {
                "english": "She told a story.",
                "german": "Sie hat eine Geschichte erzählt.",
                "alternatives": [],
                "explanation": "erzählen -> erzählt. Prefix er- -> NO ge-!",
                "sub_slug": "untrennbar-und-besonders",
            },
            {
                "english": "We visited our friends.",
                "german": "Wir haben unsere Freunde besucht.",
                "alternatives": [],
                "explanation": "besuchen -> besucht. Prefix be- -> NO ge-!",
                "sub_slug": "untrennbar-und-besonders",
            },
            {
                "english": "I went shopping yesterday.",
                "german": "Ich habe gestern eingekauft.",
                "alternatives": [],
                "explanation": "einkaufen -> eingekauft. Trennbar: ein + ge + kauft.",
                "sub_slug": "mit-haben",
            },
            # mit sein - more patterns
            {
                "english": "He woke up early.",
                "german": "Er ist früh aufgewacht.",
                "alternatives": [],
                "explanation": "aufwachen -> aufgewacht. Change of state -> sein. Trennbar: auf + ge + wacht.",
                "sub_slug": "mit-sein",
            },
            {
                "english": "I arrived at the airport.",
                "german": "Ich bin am Flughafen angekommen.",
                "alternatives": [],
                "explanation": "ankommen -> angekommen. Movement verb, trennbar -> sein.",
                "sub_slug": "mit-sein",
            },
            {
                "english": "She ran to the bus.",
                "german": "Sie ist zum Bus gelaufen.",
                "alternatives": ["Sie ist zum Bus gerannt."],
                "explanation": "laufen -> gelaufen / rennen -> gerannt. Movement -> sein.",
                "sub_slug": "mit-sein",
            },
            {
                "english": "What happened?",
                "german": "Was ist passiert?",
                "alternatives": [],
                "explanation": "passieren -> passiert. No ge- (ends in -ieren). Uses sein.",
                "sub_slug": "mit-sein",
            },
        ],
    },
    "praeteritum": {
        "questions": [
            {
                "english": "She was at the hospital.",
                "german": "Sie war im Krankenhaus.",
                "alternatives": ["Sie war in dem Krankenhaus."],
                "explanation": "sein -> war. im = in + dem.",
            },
            {
                "english": "We were late.",
                "german": "Wir waren spät.",
                "alternatives": ["Wir waren zu spät."],
                "explanation": "sein -> waren (wir/sie/Sie).",
            },
            {
                "english": "I had hunger.",
                "german": "Ich hatte Hunger.",
                "alternatives": [],
                "explanation": "haben -> hatte (ich/er/sie/es).",
            },
            {
                "english": "Did you have time yesterday?",
                "german": "Hattest du gestern Zeit?",
                "alternatives": ["Hatten Sie gestern Zeit?"],
                "explanation": "haben -> hattest (du). Question with Präteritum.",
            },
            {
                "english": "There was a problem.",
                "german": "Es gab ein Problem.",
                "alternatives": [],
                "explanation": "geben -> gab (es gab = there was). Very common in spoken German.",
            },
        ],
    },
    "negation": {
        "questions": [
            {
                "english": "I don't have a ticket.",
                "german": "Ich habe kein Ticket.",
                "alternatives": ["Ich habe keine Fahrkarte."],
                "explanation": "ein Ticket -> kein Ticket. kein replaces ein.",
            },
            {
                "english": "That is not right.",
                "german": "Das ist nicht richtig.",
                "alternatives": ["Das stimmt nicht."],
                "explanation": "nicht negates the adjective richtig. 'Das stimmt nicht' = that's not correct.",
            },
            {
                "english": "I don't speak German well.",
                "german": "Ich spreche nicht gut Deutsch.",
                "alternatives": [],
                "explanation": "nicht before the adverb/adjective it negates (gut).",
            },
            {
                "english": "We have no children.",
                "german": "Wir haben keine Kinder.",
                "alternatives": [],
                "explanation": "Plural: kein -> keine. Kinder (plural) -> keine Kinder.",
            },
            {
                "english": "He does not live here.",
                "german": "Er wohnt nicht hier.",
                "alternatives": ["Er wohnt hier nicht."],
                "explanation": "nicht negates the whole predicate. Position can vary slightly.",
            },
        ],
    },
    "konjunktionen": {
        "new_subcategories": [
            {
                "name": "wenn und aber",
                "slug": "wenn-und-aber",
                "description": "wenn (if/when) sends verb to end, aber keeps normal order",
            },
            {
                "name": "umzu und damit",
                "slug": "umzu-und-damit",
                "description": "um...zu (to, same subject) and damit (so that, different subjects)",
            },
        ],
        "questions": [
            # mehr weil/denn
            {
                "english": "She is happy because she has vacation.",
                "german": "Sie ist glücklich, weil sie Urlaub hat.",
                "alternatives": ["Sie ist glücklich, denn sie hat Urlaub."],
                "explanation": "weil: hat goes to end. denn: normal order (sie hat).",
                "sub_slug": "weil-und-denn",
            },
            {
                "english": "I can't come because I have to work.",
                "german": "Ich kann nicht kommen, weil ich arbeiten muss.",
                "alternatives": [],
                "explanation": "weil with modal: muss goes to end, arbeiten stays as infinitive before it.",
                "sub_slug": "weil-und-denn",
            },
            # dass/ob
            {
                "english": "I hope that the weather is good tomorrow.",
                "german": "Ich hoffe, dass das Wetter morgen gut ist.",
                "alternatives": [],
                "explanation": "dass: verb 'ist' moves to end of clause.",
                "sub_slug": "dass-und-ob",
            },
            {
                "english": "Do you know if the store is open?",
                "german": "Weißt du, ob der Laden geöffnet ist?",
                "alternatives": ["Weißt du, ob der Laden offen ist?", "Wissen Sie, ob der Laden geöffnet ist?"],
                "explanation": "ob: for yes/no uncertainty. Verb 'ist' at end.",
                "sub_slug": "dass-und-ob",
            },
            # wenn/aber
            {
                "english": "If I have time, I will come.",
                "german": "Wenn ich Zeit habe, komme ich.",
                "alternatives": [],
                "explanation": "wenn: verb 'habe' at end of wenn-clause. Main clause: verb first after comma.",
                "sub_slug": "wenn-und-aber",
            },
            {
                "english": "When it rains, I stay at home.",
                "german": "Wenn es regnet, bleibe ich zu Hause.",
                "alternatives": [],
                "explanation": "wenn = when/if. Verb at end of wenn-clause, verb first in main clause.",
                "sub_slug": "wenn-und-aber",
            },
            {
                "english": "I like coffee, but today I drink tea.",
                "german": "Ich mag Kaffee, aber heute trinke ich Tee.",
                "alternatives": [],
                "explanation": "aber = but. Normal word order after aber.",
                "sub_slug": "wenn-und-aber",
            },
            {
                "english": "The food is good but expensive.",
                "german": "Das Essen ist gut, aber teuer.",
                "alternatives": [],
                "explanation": "aber connecting two adjectives. Simple and common pattern.",
                "sub_slug": "wenn-und-aber",
            },
            # umzu/damit
            {
                "english": "I cook to eat.",
                "german": "Ich koche, um zu essen.",
                "alternatives": [],
                "explanation": "um...zu = in order to. Same subject. Verb at end in infinitive.",
                "sub_slug": "umzu-und-damit",
            },
            {
                "english": "I cook so that my children eat.",
                "german": "Ich koche, damit meine Kinder essen.",
                "alternatives": [],
                "explanation": "damit = so that. Different subjects (I cook, children eat). Verb at end.",
                "sub_slug": "umzu-und-damit",
            },
            {
                "english": "I go to Amman to visit my grandmother.",
                "german": "Ich fahre nach Amman, um meine Oma zu besuchen.",
                "alternatives": [],
                "explanation": "um...zu with trennbar verb: um + object + zu + infinitive.",
                "sub_slug": "umzu-und-damit",
            },
        ],
    },
    "praepositionen": {
        "questions": [
            {
                "english": "I go to the doctor on Monday.",
                "german": "Am Montag gehe ich zum Arzt.",
                "alternatives": ["Ich gehe am Montag zum Arzt."],
                "explanation": "am = an + dem (days). zum = zu + dem (going to a person/place).",
            },
            {
                "english": "She lives with her family.",
                "german": "Sie wohnt bei ihrer Familie.",
                "alternatives": ["Sie wohnt mit ihrer Familie."],
                "explanation": "bei + Dativ = at/with (someone's place). mit + Dativ = together with.",
            },
            {
                "english": "I drive with the bus to work.",
                "german": "Ich fahre mit dem Bus zur Arbeit.",
                "alternatives": [],
                "explanation": "mit + Dativ (dem Bus) = by bus. zur = zu + der (feminine).",
            },
            {
                "english": "The picture hangs on the wall.",
                "german": "Das Bild hängt an der Wand.",
                "alternatives": [],
                "explanation": "Location (wo?) -> Dativ: an + der (feminine).",
            },
            {
                "english": "I put the glass on the table.",
                "german": "Ich stelle das Glas auf den Tisch.",
                "alternatives": [],
                "explanation": "Direction (wohin?) -> Akkusativ: auf + den (masculine).",
            },
            {
                "english": "We eat at the restaurant.",
                "german": "Wir essen im Restaurant.",
                "alternatives": ["Wir essen in dem Restaurant."],
                "explanation": "Location -> Dativ: in + dem = im.",
            },
            {
                "english": "After work I go home.",
                "german": "Nach der Arbeit gehe ich nach Hause.",
                "alternatives": [],
                "explanation": "nach + Dativ = after. 'nach Hause' = going home (fixed expression).",
            },
            {
                "english": "Since two years I live in Berlin.",
                "german": "Seit zwei Jahren wohne ich in Berlin.",
                "alternatives": ["Ich wohne seit zwei Jahren in Berlin."],
                "explanation": "seit + Dativ = since/for (time). Jahren = Dativ plural of Jahr.",
            },
            {
                "english": "The pharmacy is opposite the hotel.",
                "german": "Die Apotheke ist gegenüber dem Hotel.",
                "alternatives": ["Die Apotheke ist gegenüber vom Hotel."],
                "explanation": "gegenüber + Dativ = opposite/across from.",
            },
            {
                "english": "I walk through the park.",
                "german": "Ich gehe durch den Park.",
                "alternatives": [],
                "explanation": "durch + Akkusativ = through. den (masculine Akk).",
            },
        ],
    },
    "possessivpronomen": {
        "questions": [
            {
                "english": "Her children go to school.",
                "german": "Ihre Kinder gehen in die Schule.",
                "alternatives": [],
                "explanation": "Kinder = plural -> ihre (Nominativ plural). ihr = her.",
            },
            {
                "english": "I call my brother.",
                "german": "Ich rufe meinen Bruder an.",
                "alternatives": [],
                "explanation": "Bruder = der (masculine) -> meinen (Akkusativ masculine: mein + en).",
            },
            {
                "english": "She writes to her friend.",
                "german": "Sie schreibt ihrer Freundin.",
                "alternatives": ["Sie schreibt an ihre Freundin."],
                "explanation": "Freundin = die (feminine) -> ihrer (Dativ feminine: ihr + er).",
            },
            {
                "english": "Is that your phone?",
                "german": "Ist das dein Handy?",
                "alternatives": ["Ist das Ihr Handy?"],
                "explanation": "Handy = das (neutral) -> dein (informal) / Ihr (formal). No ending in Nom. neutral.",
            },
            {
                "english": "Their apartment is small.",
                "german": "Ihre Wohnung ist klein.",
                "alternatives": [],
                "explanation": "Wohnung = die (feminine) -> ihre (their). Nominativ feminine: ihr + e.",
            },
        ],
    },
    "reflexive-verben": {
        "questions": [
            {
                "english": "I brush my teeth every morning.",
                "german": "Ich putze mir jeden Morgen die Zähne.",
                "alternatives": [],
                "explanation": "sich die Zähne putzen: Dativ reflexive (mir) because die Zähne is the Akk object.",
            },
            {
                "english": "She puts on makeup.",
                "german": "Sie schminkt sich.",
                "alternatives": [],
                "explanation": "sich schminken: sie -> sich. Akkusativ reflexive.",
            },
            {
                "english": "We are looking forward to the vacation.",
                "german": "Wir freuen uns auf den Urlaub.",
                "alternatives": [],
                "explanation": "sich freuen auf + Akk = look forward to. wir -> uns.",
            },
            {
                "english": "Can you hurry up?",
                "german": "Kannst du dich beeilen?",
                "alternatives": ["Können Sie sich beeilen?"],
                "explanation": "sich beeilen: du -> dich. With modal verb, reflexive stays near subject.",
            },
            {
                "english": "I feel well today.",
                "german": "Ich fühle mich heute gut.",
                "alternatives": ["Heute fühle ich mich gut."],
                "explanation": "sich fühlen: ich -> mich. Akkusativ reflexive.",
            },
        ],
    },
    "adjektivdeklination": {
        "new_subcategories": [
            {
                "name": "mit unbestimmtem Artikel",
                "slug": "mit-unbestimmtem-artikel",
                "description": "Adjective endings after ein/eine/ein",
            },
        ],
        "questions": [
            # mehr mit bestimmtem Artikel
            {
                "english": "The young woman works at the hospital.",
                "german": "Die junge Frau arbeitet im Krankenhaus.",
                "alternatives": [],
                "explanation": "die (Nom. fem.) -> junge (ending -e). After der/die/das: always -e in Nom.",
                "sub_slug": "mit-bestimmtem-artikel",
            },
            {
                "english": "I like the warm weather.",
                "german": "Ich mag das warme Wetter.",
                "alternatives": [],
                "explanation": "das (Akk. neutral) -> warme (ending -e).",
                "sub_slug": "mit-bestimmtem-artikel",
            },
            {
                "english": "He helps the old neighbor.",
                "german": "Er hilft dem alten Nachbarn.",
                "alternatives": [],
                "explanation": "dem (Dat. masc.) -> alten (ending -en). Dativ = always -en.",
                "sub_slug": "mit-bestimmtem-artikel",
            },
            # mit unbestimmtem Artikel (ein/eine)
            {
                "english": "A small child is playing in the park.",
                "german": "Ein kleines Kind spielt im Park.",
                "alternatives": [],
                "explanation": "ein (Nom. neutral) -> kleines. After ein: adjective shows gender -> -es.",
                "sub_slug": "mit-unbestimmtem-artikel",
            },
            {
                "english": "I see a tall man.",
                "german": "Ich sehe einen großen Mann.",
                "alternatives": [],
                "explanation": "einen (Akk. masc.) -> großen (ending -en). After einen: always -en.",
                "sub_slug": "mit-unbestimmtem-artikel",
            },
            {
                "english": "She lives in a beautiful city.",
                "german": "Sie wohnt in einer schönen Stadt.",
                "alternatives": [],
                "explanation": "einer (Dat. fem.) -> schönen. Dativ = always -en after any article.",
                "sub_slug": "mit-unbestimmtem-artikel",
            },
            {
                "english": "That is a good idea.",
                "german": "Das ist eine gute Idee.",
                "alternatives": [],
                "explanation": "eine (Nom. fem.) -> gute (ending -e). After eine: -e in Nominativ.",
                "sub_slug": "mit-unbestimmtem-artikel",
            },
        ],
    },
    "imperativ": {
        "questions": [
            {
                "english": "Read the text! (informal, du)",
                "german": "Lies den Text!",
                "alternatives": [],
                "explanation": "lesen -> Lies! Stem-vowel change e->ie in du-Imperativ.",
            },
            {
                "english": "Please give me the menu! (formal, Sie)",
                "german": "Geben Sie mir bitte die Speisekarte!",
                "alternatives": [],
                "explanation": "geben -> Geben Sie! Sie-form = infinitive + Sie.",
            },
            {
                "english": "Don't forget your passport! (informal, du)",
                "german": "Vergiss deinen Pass nicht!",
                "alternatives": ["Vergiss deinen Reisepass nicht!"],
                "explanation": "vergessen -> Vergiss! Stem-vowel change e->i. nicht = don't.",
            },
        ],
    },
    "relativsaetze": {
        "new_subcategories": [
            {
                "name": "Dativ und Präposition",
                "slug": "dativ-und-praeposition",
                "description": "Relative clauses with Dativ or with prepositions",
            },
        ],
        "questions": [
            # mehr Nominativ/Akkusativ
            {
                "english": "The car that is on the street is mine.",
                "german": "Das Auto, das in der Straße ist, ist mein Auto.",
                "alternatives": ["Das Auto, das in der Straße steht, ist meins."],
                "explanation": "Nominativ neutral: das Auto -> das. Subject in relative clause.",
                "sub_slug": "nominativ-und-akkusativ",
            },
            {
                "english": "The apple that I ate was delicious.",
                "german": "Der Apfel, den ich gegessen habe, war lecker.",
                "alternatives": [],
                "explanation": "Akkusativ masculine: der Apfel is object of essen -> den.",
                "sub_slug": "nominativ-und-akkusativ",
            },
            # Dativ
            {
                "english": "The teacher who I answer is nice.",
                "german": "Der Lehrer, dem ich antworte, ist nett.",
                "alternatives": [],
                "explanation": "Dativ: antworten takes Dativ -> der Lehrer becomes 'dem'.",
                "sub_slug": "dativ-und-praeposition",
            },
            {
                "english": "The woman who I help is my neighbor.",
                "german": "Die Frau, der ich helfe, ist meine Nachbarin.",
                "alternatives": [],
                "explanation": "Dativ feminine: helfen takes Dativ -> die Frau becomes 'der'.",
                "sub_slug": "dativ-und-praeposition",
            },
            {
                "english": "The car with which I drive is fast.",
                "german": "Das Auto, mit dem ich fahre, ist schnell.",
                "alternatives": [],
                "explanation": "Preposition + relative pronoun: mit + Dativ. das Auto -> mit dem.",
                "sub_slug": "dativ-und-praeposition",
            },
        ],
    },
    "konjunktiv-ii": {
        "questions": [
            {
                "english": "I would like to have a table for two, please.",
                "german": "Ich hätte gern einen Tisch für zwei, bitte.",
                "alternatives": ["Ich möchte einen Tisch für zwei, bitte."],
                "explanation": "hätte gern = polite restaurant request. Very common in daily life.",
            },
            {
                "english": "Would you like something to drink?",
                "german": "Möchten Sie etwas trinken?",
                "alternatives": ["Würden Sie gern etwas trinken?"],
                "explanation": "möchten = would like. Standard waiter/waitress question.",
            },
            {
                "english": "If the weather were nice, we would go to the park.",
                "german": "Wenn das Wetter schön wäre, würden wir in den Park gehen.",
                "alternatives": [],
                "explanation": "wäre = were (hypothetical). würden + infinitive = would + verb.",
            },
            {
                "english": "I should go to the doctor.",
                "german": "Ich sollte zum Arzt gehen.",
                "alternatives": [],
                "explanation": "sollte = should (Konj. II of sollen). Giving yourself advice.",
            },
            {
                "english": "If I had more money, I would buy a car.",
                "german": "Wenn ich mehr Geld hätte, würde ich ein Auto kaufen.",
                "alternatives": [],
                "explanation": "hätte = had (hypothetical). würde + infinitive = would + verb.",
            },
        ],
    },
    "komparativ-und-superlativ": {
        "questions": [
            {
                "english": "I prefer drinking tea.",
                "german": "Ich trinke lieber Tee.",
                "alternatives": [],
                "explanation": "gern -> lieber (comparative). Irregular. 'lieber' = prefer.",
            },
            {
                "english": "She is older than her brother.",
                "german": "Sie ist älter als ihr Bruder.",
                "alternatives": [],
                "explanation": "alt -> älter (Umlaut + er). Irregular comparative.",
            },
            {
                "english": "This is the most expensive phone.",
                "german": "Das ist das teuerste Handy.",
                "alternatives": [],
                "explanation": "Superlative before noun: das + teuerste. teuer -> teuerste.",
            },
        ],
    },
    "passiv": {
        "questions": [
            {
                "english": "The room is cleaned every day.",
                "german": "Das Zimmer wird jeden Tag geputzt.",
                "alternatives": ["Das Zimmer wird täglich geputzt."],
                "explanation": "Present passive: wird + Partizip II. putzen -> geputzt.",
            },
            {
                "english": "The food was cooked by my mother.",
                "german": "Das Essen wurde von meiner Mutter gekocht.",
                "alternatives": [],
                "explanation": "Past passive with agent: wurde + von + Dativ + Partizip II.",
            },
            {
                "english": "The door is being repaired.",
                "german": "Die Tür wird repariert.",
                "alternatives": [],
                "explanation": "Present passive: wird + repariert. Verbs ending in -ieren: no ge-.",
            },
        ],
    },
    # Now expand the original 7 categories
    "nominativ": {
        "questions": [
            {
                "english": "The woman is a doctor.",
                "german": "Die Frau ist Ärztin.",
                "alternatives": ["Die Frau ist eine Ärztin."],
                "explanation": "Nominativ: die Frau (subject). Professions can omit article after sein.",
            },
            {
                "english": "A child plays in the garden.",
                "german": "Ein Kind spielt im Garten.",
                "alternatives": [],
                "explanation": "Nominativ: ein Kind (neutral subject). No change from basic form.",
            },
            {
                "english": "My parents are from Jordan.",
                "german": "Meine Eltern kommen aus Jordanien.",
                "alternatives": ["Meine Eltern sind aus Jordanien."],
                "explanation": "Nominativ plural: meine Eltern (subject). kommen aus = come from.",
            },
            {
                "english": "Who is that?",
                "german": "Wer ist das?",
                "alternatives": [],
                "explanation": "Wer = who (Nominativ). Asking about the subject.",
            },
            {
                "english": "The bus comes in five minutes.",
                "german": "Der Bus kommt in fünf Minuten.",
                "alternatives": [],
                "explanation": "Nominativ: der Bus (subject). in + Dativ for time expressions.",
            },
        ],
    },
    "akkusativ": {
        "questions": [
            {
                "english": "I need a new bag.",
                "german": "Ich brauche eine neue Tasche.",
                "alternatives": [],
                "explanation": "Akkusativ feminine: eine neue Tasche. brauchen takes Akkusativ.",
            },
            {
                "english": "Do you have a reservation?",
                "german": "Haben Sie eine Reservierung?",
                "alternatives": ["Hast du eine Reservierung?"],
                "explanation": "Akkusativ feminine: eine Reservierung. haben takes Akkusativ.",
            },
            {
                "english": "I am looking for the train station.",
                "german": "Ich suche den Bahnhof.",
                "alternatives": [],
                "explanation": "Akkusativ masculine: der Bahnhof -> den Bahnhof. suchen takes Akk.",
            },
            {
                "english": "She eats an apple every day.",
                "german": "Sie isst jeden Tag einen Apfel.",
                "alternatives": [],
                "explanation": "Akkusativ masculine: ein Apfel -> einen Apfel. jeden Tag = every day (Akk time).",
            },
            {
                "english": "I don't know this word.",
                "german": "Ich kenne dieses Wort nicht.",
                "alternatives": [],
                "explanation": "Akkusativ neutral: dieses Wort. kennen takes Akkusativ.",
            },
        ],
    },
    "dativ": {
        "questions": [
            {
                "english": "Can you help me?",
                "german": "Kannst du mir helfen?",
                "alternatives": ["Können Sie mir helfen?"],
                "explanation": "helfen takes Dativ: ich -> mir.",
            },
            {
                "english": "I give the waiter a tip.",
                "german": "Ich gebe dem Kellner ein Trinkgeld.",
                "alternatives": [],
                "explanation": "geben: Dativ (dem Kellner = to whom) + Akkusativ (ein Trinkgeld = what).",
            },
            {
                "english": "The food tastes good to me.",
                "german": "Das Essen schmeckt mir gut.",
                "alternatives": ["Mir schmeckt das Essen gut."],
                "explanation": "schmecken takes Dativ: ich -> mir. Very common at restaurants!",
            },
            {
                "english": "She sends her mother a message.",
                "german": "Sie schickt ihrer Mutter eine Nachricht.",
                "alternatives": [],
                "explanation": "schicken: Dativ (ihrer Mutter = to whom) + Akkusativ (eine Nachricht = what).",
            },
            {
                "english": "It goes well for us.",
                "german": "Es geht uns gut.",
                "alternatives": ["Uns geht es gut."],
                "explanation": "gehen (how are you): Dativ. wir -> uns. 'Wie geht es Ihnen?' uses same pattern.",
            },
        ],
    },
    "w-frage": {
        "questions": [
            {
                "english": "Where do you live?",
                "german": "Wo wohnst du?",
                "alternatives": ["Wo wohnen Sie?"],
                "explanation": "Wo = where (location). W-word + verb + subject.",
            },
            {
                "english": "How much does this cost?",
                "german": "Wie viel kostet das?",
                "alternatives": ["Was kostet das?"],
                "explanation": "Wie viel = how much. Very useful for shopping.",
            },
            {
                "english": "When does the train leave?",
                "german": "Wann fährt der Zug ab?",
                "alternatives": ["Wann fährt der Zug?"],
                "explanation": "Wann = when. abfahren = to depart (trennbar).",
            },
            {
                "english": "How long does the course last?",
                "german": "Wie lange dauert der Kurs?",
                "alternatives": [],
                "explanation": "Wie lange = how long (duration). dauern = to last.",
            },
            {
                "english": "Why don't you speak with me?",
                "german": "Warum sprichst du nicht mit mir?",
                "alternatives": ["Warum sprechen Sie nicht mit mir?"],
                "explanation": "Warum = why. sprechen mit + Dativ.",
            },
        ],
    },
    "frage": {
        "questions": [
            {
                "english": "Do you have a room available?",
                "german": "Haben Sie ein Zimmer frei?",
                "alternatives": ["Hast du ein Zimmer frei?"],
                "explanation": "Yes/no question: verb first. Very useful for hotels.",
            },
            {
                "english": "Is this seat taken?",
                "german": "Ist dieser Platz frei?",
                "alternatives": ["Ist hier noch frei?"],
                "explanation": "Verb first for yes/no question. Common in restaurants/buses.",
            },
            {
                "english": "Can I pay by card?",
                "german": "Kann ich mit Karte bezahlen?",
                "alternatives": ["Kann ich mit Karte zahlen?"],
                "explanation": "Yes/no with modal verb first. Essential for shopping.",
            },
            {
                "english": "Are you coming tomorrow?",
                "german": "Kommst du morgen?",
                "alternatives": ["Kommen Sie morgen?"],
                "explanation": "Simple yes/no: verb + subject. No W-word needed.",
            },
            {
                "english": "Did you already eat?",
                "german": "Hast du schon gegessen?",
                "alternatives": ["Haben Sie schon gegessen?"],
                "explanation": "Perfekt question: Hast du + ... + Partizip II?",
            },
        ],
    },
    "trennbare_verben": {
        "questions": [
            {
                "english": "I get up at 7 o'clock.",
                "german": "Ich stehe um 7 Uhr auf.",
                "alternatives": ["Ich stehe um sieben Uhr auf."],
                "explanation": "aufstehen: stehe...auf. Prefix goes to end.",
            },
            {
                "english": "She calls her mother every day.",
                "german": "Sie ruft ihre Mutter jeden Tag an.",
                "alternatives": ["Sie ruft jeden Tag ihre Mutter an."],
                "explanation": "anrufen: ruft...an. Prefix goes to end.",
            },
            {
                "english": "We go grocery shopping on Saturday.",
                "german": "Wir kaufen am Samstag ein.",
                "alternatives": ["Am Samstag kaufen wir ein."],
                "explanation": "einkaufen: kaufen...ein. Very common daily verb.",
            },
            {
                "english": "The train arrives at 3 PM.",
                "german": "Der Zug kommt um 15 Uhr an.",
                "alternatives": ["Der Zug kommt um drei Uhr an."],
                "explanation": "ankommen: kommt...an. Prefix to end.",
            },
            {
                "english": "Please fill out this form.",
                "german": "Füllen Sie bitte dieses Formular aus.",
                "alternatives": ["Füll bitte dieses Formular aus."],
                "explanation": "ausfüllen: füllen...aus. Common at offices, hotels, doctors.",
            },
        ],
    },
    "modalverben": {
        "questions": [
            {
                "english": "I have to go to the doctor tomorrow.",
                "german": "Ich muss morgen zum Arzt gehen.",
                "alternatives": ["Morgen muss ich zum Arzt gehen."],
                "explanation": "müssen = must/have to. Modal verb conjugated, main verb infinitive at end.",
            },
            {
                "english": "May I sit here?",
                "german": "Darf ich mich hier setzen?",
                "alternatives": ["Darf ich hier sitzen?"],
                "explanation": "dürfen = may/allowed to. Very polite. Question: modal first.",
            },
            {
                "english": "She wants to learn German.",
                "german": "Sie will Deutsch lernen.",
                "alternatives": [],
                "explanation": "wollen = want to. will (sie/er), not 'willt'. lernen at end.",
            },
            {
                "english": "You should drink more water.",
                "german": "Du sollst mehr Wasser trinken.",
                "alternatives": ["Sie sollen mehr Wasser trinken."],
                "explanation": "sollen = should. sollst (du). Advice/recommendation.",
            },
            {
                "english": "We can speak a little German.",
                "german": "Wir können ein bisschen Deutsch sprechen.",
                "alternatives": [],
                "explanation": "können = can/able to. können (wir). sprechen at end.",
            },
        ],
    },
}


class Command(BaseCommand):
    help = "Expand grammar questions for all 20 categories"

    def handle(self, *args, **options):
        created_subs = 0
        created_qs = 0
        skipped = 0

        for cat_slug, data in EXTRA_QUESTIONS.items():
            try:
                cat = GrammarCategory.objects.get(slug=cat_slug)
            except GrammarCategory.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"Category not found: {cat_slug}"))
                continue

            # Create any new subcategories
            for sub_data in data.get("new_subcategories", []):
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

            # Add questions
            for q_data in data["questions"]:
                sub_slug = q_data.get("sub_slug")
                sub = None
                if sub_slug:
                    try:
                        sub = GrammarSubcategory.objects.get(slug=sub_slug, grammar_category=cat)
                    except GrammarSubcategory.DoesNotExist:
                        pass
                else:
                    sub = GrammarSubcategory.objects.filter(grammar_category=cat).first()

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
                else:
                    skipped += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"\nDone! Created {created_subs} new subcategories, {created_qs} new questions. "
                f"({skipped} already existed)"
            )
        )

        self.stdout.write("\n=== Final counts ===")
        for cat in GrammarCategory.objects.all():
            q_count = GrammarQuestion.objects.filter(grammar_category=cat).count()
            self.stdout.write(f"  {cat.name:<30} {q_count} questions")
        total = GrammarQuestion.objects.count()
        self.stdout.write(self.style.SUCCESS(f"\nTotal: {total} questions across {GrammarCategory.objects.count()} categories"))
