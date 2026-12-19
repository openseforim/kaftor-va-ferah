"""Settings of the Kaftor va-Feraḥ reader, used by build_site.py and make_scans.py."""
from pathlib import Path

SHORT = "Estori ha-Parḥi, Kaftor va-Feraḥ"
TITLE_HE = "כפתור ופרח"
TITLE_HTML = "Estori ha-Parḥi, <i>Kaftor va-Feraḥ</i>"
SUBTITLE = "Geography and realia of the Land of Israel (1322), with an English translation paragraph by paragraph"
EDITION = "ed. A. M. Luncz, Jerusalem 1897–99"
SCAN_NAME = "the HebrewBooks scan"
NOTES_HEAD = "Luncz's notes (Jerusalem 1897–99)"
PLANNED_TOPICS = {
    11: "borders and cities of the Land of Israel",
    16: "priestly gifts, redemption of the firstborn, coins, weights, and measures",
}

SCANS_DIR = Path(
    r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\openseforim-scans\scans\estori-haparhi-kaftor-va-ferah"
)
PDFS = {
    "v1": SCANS_DIR / "hebrewbooks_32811_luncz_part1_1897.pdf",
    "v2": SCANS_DIR / "hebrewbooks_32812_luncz_part2_1899.pdf",
}


def scan_url(stem):
    """Direct link to the corresponding HebrewBooks PDF page (32811 = Part 1, 32812 = Part 2)."""
    vol, pg = stem.split("_p")
    req = 32811 if vol == "v1" else 32812
    return f"https://hebrewbooks.org/pdfpager.aspx?req={req}&st=&pgnum={int(pg)}"


PARTS = {
    1: ("Chapter 6 (part 1): Jerusalem and the Temple site",
        "Shiloh, Nov, Giv'on, and the eternal sanctity of Jerusalem; Mount Scopus and the ashes heap; "
        "the special laws of Jerusalem; sacrifices and priestly lineage after the Destruction",
        ["v1_p113+1", "v1_p114", "v1_p115", "v1_p116", "v1_p117", "v1_p118", "v1_p119", "v1_p120",
         "v1_p121", "v1_p122", "v1_p123", "v1_p124", "v1_p125", "v1_p126", "v1_p127", "v1_p128-1"]),
    2: ("Chapter 6 (part 2): The Temple Mount, its gates, and the geography of Jerusalem",
        "Dimensions of the Temple Mount, gates, and courtyards; eyewitness observations in 1322; "
        "the Ein Etam aqueduct, elevation, and latitude and longitude of Jerusalem",
        ["v1_p128+1", "v1_p129", "v1_p130", "v1_p131", "v1_p133", "v1_p134", "v1_p135", "v1_p136",
         "v1_p137", "v1_p138", "v1_p139", "v1_p140", "v1_p141", "v1_p142", "v1_p143", "v1_p144",
         "v1_p145", "v1_p146", "v1_p147-1"]),
    3: ("Chapter 6 (part 3): The concealed Temple site and mourning for Jerusalem",
        "Why the Torah concealed the Temple site (Guide 3:45), the name Jerusalem, the hiding of the "
        "Tent of Meeting, and the laws of rending garments over Jerusalem and the cities of Judah",
        ["v1_p147+1", "v1_p148", "v1_p149-3"]),
    4: ("Chapter 6 (part 4, installment 1): Tisha b’Av and mourning for Jerusalem",
        "Fasting, vows, wedding customs, music, and pilgrimage to Jerusalem (English translation by Codex, OpenAI)",
        ["v1_p149+3", "v1_p150", "v1_p151", "v1_p152", "v1_p153", "v1_p154-4"]),
    5: ("Chapter 6 (part 4, installment 2): Chronology and prayer for the Temple",
        "Draft English translation by Codex (OpenAI), Luncz pp. 112–114",
        ["v1_p154+4", "v1_p155", "v1_p156-3"]),
    6: ("Chapter 6 (part 4, installment 3): Beit Ḥonyo, Zion, Hebron, and Sinai",
        "Draft English translation by Codex (OpenAI), Luncz pp. 114–118",
        ["v1_p156+3", "v1_p157", "v1_p158", "v1_p159", "v1_p160"]),
    7: ("Chapter 7 (part 1): The Jordan",
        "Draft English translation by Codex (OpenAI), Luncz pp. 119–121",
        ["v1_p161", "v1_p162", "v1_p163-7"]),
    8: ("Chapter 7 (part 2): Beit She’an",
        "Beit She’an’s status, its synagogue and produce, and Saul’s burial",
        ["v1_p163+7", "v1_p164", "v1_p165", "v1_p166-4"]),
    9: ("Chapter 7 (part 3): Seas, rivers, and the boundaries of the land",
        "Draft English translation by Codex (OpenAI), Luncz pp. 124–127",
        ["v1_p166+4", "v1_p167", "v1_p168", "v1_p169-6"]),
    10: ("Chapter 7 (part 4): Ramla, Gaza, and Ashkelon",
         "Ramla and its neighbors, the status of coastal towns, and local law",
         ["v1_p169+6", "v1_p170", "v1_p171", "v1_p172-2"]),
    11: ("Chapter 7 (part 5): Tiberias",
         "Synagogues and local customs, the Sea of Tiberias, and the names of the city",
         ["v1_p172+2", "v1_p173", "v1_p174", "v1_p175-4"]),
    12: ("Chapter 7 (part 6): The hot springs of Tiberias",
         "Bathing and cooking on Shabbat, and washing the hands with spring water",
         ["v1_p175+4", "v1_p176", "v1_p177", "v1_p178-5"]),
    13: ("Chapter 7 (part 7): Tiberias, Rabbi Akiva, and remembrance",
         "Tiberias in rabbinic tradition, Rabbi Akiva’s disciples, and mourning during the Omer",
         ["v1_p178+5", "v1_p179", "v1_p180-2"]),
    14: ("Chapter 7 (part 8): The journeys of the Shekhinah and the Sanhedrin",
         "The Sanhedrin’s return to Tiberias and the location of Miriam’s well",
         ["v1_p180+2", "v1_p181-5"]),
    15: ("Chapter 8 (part 1): Towns walled in the days of Joshua",
         "The sanctity of walled towns, the borders of Bashan, and when to read the Megillah",
         ["v1_p181+5", "v1_p182", "v1_p183-6"]),
    16: ("Chapter 8 (part 2): Reading the Megillah and inheriting the land",
         "Doubtful cases, Jerusalem and Tiberias, and the claims of Abraham’s heirs",
         ["v1_p183+6", "v1_p184", "v1_p185-4"]),
    17: ("Chapter 9 (part 1): The western boundary of the Land of Israel",
         "The islands of the Mediterranean, Mount Hor, and Rabbi Yehudah’s view of the boundary",
         ["v1_p185+4", "v1_p186", "v1_p187-9"]),
    18: ("Chapter 9 (part 2): Latitude and the limits of the Land of Israel",
         "The third and fourth climes, the latitude of Jerusalem, and the limits proposed by Maimonides",
         ["v1_p187+9", "v1_p188", "v1_p189-3"]),
    19: ("Chapter 9 (part 3): Islands and cities west of the Land of Israel",
         "Cyprus, Rhodes, and the western Mediterranean in the debate over Rabbi Yehudah’s ruling",
         ["v1_p189+3", "v1_p190", "v1_p191"]),
    20: ("Chapter 11 (part 1): The boundaries of the Land of Israel",
         "Why the itinerary in Numbers takes precedence over other descriptions of the land",
         ["v1_p288", "v1_p289-3"]),
    21: ("Chapter 11 (part 2): From the Dead Sea to the Wadi of Egypt",
         "The southern boundary, the Shihor, and Estori’s account of Wadi al-ʿArish",
         ["v1_p289+3", "v1_p290", "v1_p291-1"]),
    22: ("Chapter 11 (part 3): In search of Mount Hor",
         "The headlands of the Mediterranean coast and the towns of Asher",
         ["v1_p291+1", "v1_p292", "v1_p293-4"]),
    23: ("Chapter 11 (part 4): Gebal and Sidon",
         "The grapes of Gebala and a dispute over the northern boundary",
         ["v1_p293+4", "v1_p294", "v1_p295-0"]),
    24: ("Chapter 11 (part 5): From Mount Hor to the Wadi of Egypt",
         "Hamath, Tripoli, and Beirut, followed by a survey of the coast from north to south",
         ["v1_p295+0", "v1_p296-3"]),
    25: ("Chapter 11 (part 6): Tyre, Sidon, and the territory of Asher",
         "What the rule of foreign kings meant for the sanctity of the land",
         ["v1_p296+3", "v1_p297-2"]),
    26: ("Chapter 11 (part 7): Ekron and Caesarea",
         "Which Caesarea did the Sages call the daughter of Edom?",
         ["v1_p297+2", "v1_p298", "v1_p299-2"]),
    27: ("Chapter 11 (part 8): From Mount Hor to the Dead Sea",
         "Hamath, Hazar-enan, and the eastern boundary by way of the Sea of Galilee",
         ["v1_p299+2", "v1_p300", "v1_p301-1"]),
    28: ("Chapter 11 (part 9): The seven nations of Canaan",
         "Why the Torah sometimes names only five or six nations",
         ["v1_p301+1", "v1_p302", "v1_p303-2"]),
    29: ("Chapter 11 (part 10): From Joshua to Solomon",
         "The lands left unconquered and the extent of the kingdom from Lebo-hamath to the Wadi of Egypt",
         ["v1_p303+2", "v1_p304", "v1_p305-3"]),
    30: ("Chapter 11 (part 11): Three regions for the sabbatical year and ḥallah",
         "The two conquests and the boundaries at Keziv, the River, and Mount Amana",
         ["v1_p305+3", "v1_p306", "v1_p307-3"]),
    31: ("Chapter 11 (part 12): From the Wadi of Egypt to Mount Hor",
         "The limits of the first conquest and the lands David left unconquered",
         ["v1_p307+3", "v1_p308-4"]),
    32: ("Chapter 11 (part 13): Aram, Tyre, and the laws of the camp",
         "Damascus and Tadmor, Solomon’s treaty with Hiram, and exemptions during the conquest",
         ["v1_p308+4", "v1_p309", "v1_p310-3"]),
    33: ("Chapter 11 (part 14): Rekem and the frontier towns",
         "Bills of divorce and the limits of the second conquest",
         ["v1_p310+3", "v1_p311", "v1_p312", "v1_p313-2"]),
    34: ("Chapter 11 (part 15): The borders of the Torah and the two conquests",
         "The distances from Acre and the place of Tiberias at the center of the land",
         ["v1_p313+2", "v1_p314-3"]),
    35: ("Chapter 11 (part 16): Tithes and the status of Acre",
         "Where produce comes from and how the Sages treated Acre and Keziv",
         ["v1_p314+3", "v1_p315", "v1_p316-4"]),
    36: ("Chapter 11 (part 17): Beit She’an, Ashkelon, and Caesarea",
         "Exemption from tithes and the ritual purity of the frontier towns",
         ["v1_p316+4", "v1_p317", "v1_p318-4"]),
    37: ("Chapter 11 (part 18): The road from Acre to Keziv",
         "The strip of land along the road and the location of the Ladder of Tyre",
         ["v1_p318+4", "v1_p319", "v1_p320", "v1_p321-1"]),
    38: ("Chapter 11 (part 19): From the coast to Antioch",
         "Laodicea, the entrance to Hamath, and the status of Syria",
         ["v1_p321+1", "v1_p322", "v1_p323-4"]),
    39: ("Chapter 11 (part 20): Judah and Galilee",
         "The divisions of the land and how to find its ancient towns",
         ["v1_p323+4", "v1_p324", "v1_p325-3"]),
    40: ("Chapter 11 (part 21): From Dan to Safed",
         "Banias, Birya, and the boundaries of Naphtali",
         ["v1_p325+3", "v1_p326", "v1_p327-7"]),
    41: ("Chapter 11 (part 22): From Safed to Shechem",
         "The honey of Tzofim, the shores of the lake, and Joseph’s tomb",
         ["v1_p327+7", "v1_p328", "v1_p329", "v1_p330-4"]),
    42: ("Chapter 11 (part 23): From Dan to the Mediterranean",
         "Gush Ḥalav, Meron, and the territories of Asher and Zebulun",
         ["v1_p330+4", "v1_p331", "v1_p332-5"]),
    43: ("Chapter 11 (part 24): From Beit She’an to Sepphoris",
         "Jezreel, Shunem, Mount Tabor, and the towns of the valley",
         ["v1_p332+5", "v1_p333", "v1_p334", "v1_p335-4"]),
    44: ("Chapter 11 (part 25): From Shunem to Shechem",
         "The Jezreel Valley, Samaria, and the mountains of Gerizim and Ebal",
         ["v1_p335+4", "v1_p336", "v1_p337-3"]),
    45: ("Chapter 11 (part 26): Shiloh, Bethel, and Gilgal",
         "The road to Jerusalem and the sanctuaries of the early Israelites",
         ["v1_p337+3", "v1_p338", "v1_p339", "v1_p340-5"]),
    46: ("Chapter 11 (part 27): Visiting holy places",
         "Rachel’s tomb, Hebron, and the Cave of Machpelah",
         ["v1_p340+5", "v1_p341", "v1_p342-3"]),
    47: ("Chapter 11 (part 28): From Jerusalem to the southern border",
         "Lod, Yavneh, the coastal towns, and the Wadi of Egypt",
         ["v1_p342+3", "v1_p343", "v1_p344", "v1_p345", "v1_p346-3"]),
    48: ("Chapter 11 (part 29): The territories of the tribes",
         "Judah, Ephraim, and the lands around the Valley of Jezreel",
         ["v1_p346+3", "v1_p347", "v1_p348-3"]),
    49: ("Chapter 11 (part 30): The northern tribes and the limits of settlement",
         "The coast of Asher and Zebulun, distances, and the towns left unconquered",
         ["v1_p348+3", "v1_p349", "v1_p350-5"]),
    50: ("Chapter 11 (part 31): Across the Jordan",
         "The inheritance of Reuben, Gad, and half the tribe of Manasseh",
         ["v1_p350+5", "v1_p351", "v1_p352", "v1_p353-3"]),
    51: ("Chapter 11 (part 32): From Mahanaim to the Sea of Galilee",
         "The Jabbok, Jabesh-gilead, and the boundaries of Gad",
         ["v1_p353+3", "v1_p354"]),
    52: ("Chapter 16 (part 1): Priestly gifts in the Land and abroad",
         "Foreleg, cheeks, and maw in Israel and outside the Land, and the story of Rav Kahana and R. Yoḥanan",
         ["v2_p007", "v2_p008", "v2_p009-3"]),
    53: ("Chapter 16 (part 2): R. Yoḥanan, the laws of the gifts, and first shearings",
         "R. Yoḥanan ben Nappaḥa, exemptions for priests and Levites, and the laws of the first of the shearings",
         ["v2_p009+3", "v2_p010", "v2_p011", "v2_p012", "v2_p013-2"]),
    54: ("Chapter 16 (part 3): The perutah, provincial silver, and the zuz",
         "Introducing coin weights, the perutah of Rav Hai Gaon and the Rif, and the zuz of ninety-six barleycorns",
         ["v2_p013+2", "v2_p014", "v2_p015", "v2_p016-1"]),
    55: ("Chapter 16 (part 4): The shekel, the sela, and Maimonides on the perutah",
         "Biblical shekel and beka, rabbinic sela, and Maimonides’ reckoning of thirty-two barleycorns to the shekel",
         ["v2_p016+1", "v2_p017", "v2_p018", "v2_p019-1"]),
    56: ("Chapter 16 (part 5): Rav Hai Gaon, the Rif, Tyrian silver, and the kikar",
         "The maneh, the qirat and ḥabbah, gold dinars, darkons, Tyrian and provincial silver, and the talent",
         ["v2_p019+1", "v2_p020", "v2_p021", "v2_p022-1"]),
    57: ("Chapter 16 (part 6): The dirham, the ketubbah, and Mishnah values",
         "Arab and Canaanite dirhams, copper fulus, Maimonides’ bekhorot and ketubbah weights, and Mishnah valuations",
         ["v2_p022+1", "v2_p023", "v2_p024", "v2_p025", "v2_p026-1"]),
    58: ("Chapter 16 (part 7): Pure silver, French tournois, and the silver mark",
         "Converting between coin systems, local currencies in Egypt and Acre, and French silver tournois and marks",
         ["v2_p026+1", "v2_p027", "v2_p028", "v2_p029", "v2_p030-1"]),
    59: ("Chapter 16 (part 8): Rashi, Ibn Janaḥ, R. Baruch, the Rosh, and the Rashba",
         "Comparing Talmudic and medieval authorities on the sela, five sela'im of redemption, and the maneh",
         ["v2_p030+1", "v2_p031", "v2_p032", "v2_p033", "v2_p034-4"]),
    60: ("Chapter 16 (part 9): Ranking the authorities and an eyewitness Second Temple shekel",
         "Ordering eight authorities by coin weight, Estori’s Second Temple shekel, and a synthesis of the sela and maneh",
         ["v2_p034+4", "v2_p036", "v2_p037", "v2_p038-2"]),
    61: ("Chapter 16 (part 10): Comparing the authorities, the maneh, and the gold dinar",
         "Comparing medieval authorities on the maneh and sela, the Rif’s Kairouan maneh, and the gold dinar",
         ["v2_p038+2", "v2_p039", "v2_p040", "v2_p041-1"]),
    62: ("Chapter 16 (part 11): Biblical sums: Araunah’s threshing floor, Machpelah, and Joseph’s sale",
         "Reconciling Samuel and Chronicles on the Temple site, the Cave of Machpelah, and biblical weights in silver and gold",
         ["v2_p041+1", "v2_p042", "v2_p043", "v2_p044-1"]),
    63: ("Chapter 16 (part 12): Fines, seizing a mitzvah, and rabbinic coin valuations",
         "Fixed Talmudic fines, seizing a mitzvah from another, stolen grain, and whether rabbinic fines follow local coin weights",
         ["v2_p044+1", "v2_p045", "v2_p046-2"]),
    64: ("Chapter 16 (part 13): Dry and liquid measures: the ḥomer, ephah, omer, and hin",
         "Biblical and rabbinic dry and liquid measures, their silver-weight equivalents, and the measure of a revi'it",
         ["v2_p046+2", "v2_p047", "v2_p048", "v2_p049", "v2_p050-1"]),
    65: ("Chapter 16 (part 14): Drawn water in a mikveh and the measure of a revi'it",
         "Three logs of drawn water in a mikveh, channeled conduits, and Maimonides and Naḥmanides on the revi'it and challah",
         ["v2_p050+1", "v2_p051", "v2_p052"]),
    66: ("Chapter 16 (part 15): Animal tithe and the firstborn of kosher animals",
         "Laws of the animal tithe and firstborn kosher livestock outside the Land of Israel",
         ["v2_p053", "v2_p054", "v2_p055-4"]),
    67: ("Chapter 16 (part 16): The firstborn donkey and redemption of the firstborn son",
         "Redeeming or decapitating the firstborn donkey, the order and blessings of pidyon ha-ben, and conditional gifts",
         ["v2_p055+4", "v2_p056", "v2_p057", "v2_p058"]),
    68: ("Chapter 47 (Transjordan, part 1): Edom, Moab, Ammon, and the geography of Transjordan",
         "Estori’s tour from Edom (al-Shawbak) through Moab, Arnon, Heshbon, Jabbok, Gilead, Bashan, Golan, and Mount Hermon, and Sihon’s conquest",
         ["v2_p261+1", "v2_p262", "v2_p263", "v2_p264", "v2_p265-2"]),
    69: ("Chapter 47 (Transjordan, part 2): Sihon, Og, and what the Sages mean by Ammon and Moab",
         "Dividing the conquered territories, why Sihon’s and Og’s lands kept their older names, karka einah nigzelet, and Transjordan in Tannaitic sources",
         ["v2_p265+2", "v2_p266", "v2_p267-2"]),
    70: ("Chapter 47 (Transjordan, part 3): Tithes, Sabbatical law, and first fruits in Transjordan",
         "Rabbinic authorities (R. Samson, Semag, Rabbenu Tam, Rashi, Maimonides) on Ammon and Moab versus Transjordan proper for tithes, Sabbatical produce, and bikkurim",
         ["v2_p267+2", "v2_p268", "v2_p269-2"]),
    71: ("Chapter 47 (Transjordan, part 4): The dimensions of Moses’ conquest and his kingship",
         "Equating Moses’ Transjordan with western Israel, cities of refuge, hints of the Messiah, and Moses’ kingship, birth, and burial between Reuben and Gad",
         ["v2_p269+2", "v2_p270", "v2_p271", "v2_p272-4"]),
}

ABOUT = """Ishtori (Estori) ha-Parḥi (c. 1280–c. 1355), a Provençal scholar exiled from France in 1306 who settled in
Beit She'an and spent seven years travelling the Land of Israel, completed <i>Kaftor va-Feraḥ</i> in 1322. It is the
earliest comprehensive Hebrew work on the historical geography, borders, sites, coins, weights, measures, and
agricultural halakhah of the Land of Israel. No complete English translation is known."""

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> the annotated edition of Abraham Moses Luncz, Jerusalem 1897–1899 (public domain). Scans:
<a href="https://hebrewbooks.org/32811">HebrewBooks 32811</a> (Part 1, 1897) and
<a href="https://hebrewbooks.org/32812">HebrewBooks 32812</a> (Part 2, 1899).</li>
<li><b>Notes:</b> Luncz's public-domain footnotes (sources, textual variants, and geographical remarks) are translated
below the text of each part with their numbering reset per part.</li>
<li><b>OCR:</b> Kraken with the PP-OCRv6 model, checked line by line against 2× strips of the scan. Spelling,
abbreviations, and vocalized names are kept as printed.</li>
<li><b>Not used as a source:</b> R. Joseph Blumenfeld's <i>Gan Yosef</i> edition (New York 1958–1964) is in copyright
and is neither used as a base text nor translated here.</li>
</ul>

<h2>Scope and method</h2>
<ul>
<li><b>Selected chapters.</b> This edition focuses on the geography and realia chapters: Chapters 6–9 (Jerusalem, the
Jordan, Beit She'an, Gaza, Ashkelon, Tiberias, walled towns, Mediterranean islands), Chapter 11 (borders and towns of
the Land of Israel), Chapter 16 (priestly gifts, redemption of the firstborn, coins, weights, and measures), and the
geographical section of Chapter 47 (Edom, Moab, Ammon, Sihon, Og, and Moses' Transjordan conquest). A
<a href="places.html">place index</a> lists Estori's sites and Arabic identifications across all translated parts.</li>
<li><b>Rows.</b> Long printed blocks are divided into readable Hebrew/English paragraph pairs at natural topic shifts.</li>
<li><b>English.</b> Close to the Hebrew; Estori's citations are kept as he gives them and linked where matched in the
Sefaria corpus, with the translator's biblical and explanatory additions in <span class="ref">[gray brackets]</span>.</li>
<li><b>Uncertain renderings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> Parts 1–3 and 52–71 were translated by Gemini (Google), directed and reviewed by Ezra Brand. Parts 4–51 were translated by Codex (OpenAI).</li>
</ul>

<h2>Translations that exist</h2>
<ul><li>None known in English.</li></ul>"""

WORK = {
    "schema": 1,
    "slug": "kaftor-va-ferah",
    "order": 39,
    "kind": "translation",
    "title": "Estori ha-Parḥi, *Kaftor va-Feraḥ*",
    "short_title": "*Kaftor va-Feraḥ*",
    "title_he": TITLE_HE,
    "author": "Estori ha-Parḥi (c. 1280–c. 1355)",
    "source_lang": "Hebrew",
    "status_label": "Complete · Chapters 6–9, 11, 16, and 47 (Transjordan) complete",
    "start": "part-01.html",
    "start_label": "Chapter 6 (part 1)",
    "summary": "The first comprehensive Hebrew geography and realia of the Land of Israel (1322), with an English translation paragraph by paragraph.",
    "base_edition": {
        "label": "ed. A. M. Luncz, Jerusalem 1897–99; HebrewBooks 32811/32812",
        "scan_url": "https://hebrewbooks.org/32811",
        "scan_rights": {"name": "public domain"},
    },
    "method": "Paragraph-aligned Hebrew and English; Hebrew from Kraken OCR checked against the Luncz scan, with Luncz's footnotes translated below each part.",
    "cite": "Estori ha-Parḥi, *Kaftor va-Feraḥ*, Hebrew text (ed. Luncz 1897–99) with English translation, ed. Ezra Brand. Open Seforim",
    "url": "https://openseforim.org/kaftor-va-ferah/",
    "repo": "https://github.com/openseforim/kaftor-va-ferah",
    "doi": "10.5281/zenodo.25419408",
    "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"},
}
