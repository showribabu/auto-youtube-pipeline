"""
documentary_vault.py - Rich Real-Place, Temple, Historical & Science Documentary Vault

Inspired by top Telugu documentary Reels (@siri_offical1, @peexplainstelugu):
- Every story targets real temples, famous monuments, historical heroes, or iconic engineering wonders.
- Includes real GPS coordinates, historical era/location subtitles, split-screen card metadata,
  per-scene Wikimedia Commons / Wikipedia real photo queries, and deep understandable Telugu explanations.
"""

from datetime import datetime, timezone
import hashlib


DOCUMENTARY_STORIES = [
    {
        "id": "doc_pamban_bridge_engineering",
        "category": "trending_facts",
        "gps": "9.2827° N, 79.2089° E",
        "location_en": "RAMESWARAM · TAMIL NADU · 1914–2025",
        "wiki_slug": "Pamban_Bridge",
        "search_query": "Pamban Railway Bridge Rameswaram India",
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "ఒకే దారిలో రైలు మరియు ఓడ వెళ్లే సముద్రపు అద్భుతం ఎక్కడ ఉందో తెలుసా?",
            "title": "రామేశ్వరం పాంబన్ వంతెన అసలు చరిత్ర: 1914 నాటి ఇంజనీరింగ్ అద్భుతం!",
            "lines": [
                "భారతదేశాన్ని రామేశ్వరం ద్వీపంతో కలిపే పాంబన్ సముద్ర రైల్వే వంతెనను 1914లో బ్రిటిష్ ఇంజనీర్లు నిర్మించారు.",
                "బంగాళాఖాతం ఉప్పుగాలి మధ్య రెండు కిలోమీటర్ల పొడవున 143 రాతి పిల్లర్లపై ఈ బ్రిడ్జి నిలబడింది.",
                "కింద నుంచి పెద్ద ఓడలు వెళ్లాల్సి వచ్చినప్పుడు, మధ్యలో ఉన్న భాగాన్ని మనుషులే చేత్తో లివర్లు తిప్పి పైకి లేపేవారు!",
                "వందేళ్లకు పైగా సముద్రపు అలలను తట్టుకుని, దేశంలోనే అత్యంత ప్రమాదకర రైల్వే మార్గంగా పేరు తెచ్చుకుంది.",
                "ఇప్పుడు పాత వంతెన పక్కనే, అత్యాధునిక సెన్సర్లతో దేశపు మొట్టమొదటి వర్టికల్ లిఫ్ట్ సముద్ర బ్రిడ్జిని నిర్మించారు.",
                "కొత్త బ్రిడ్జిలో 72 మీటర్ల మధ్య భాగం కేవలం ఐదు నిమిషాల్లో లిఫ్ట్‌లా 17 మీటర్లు పైకి లేస్తుంది!"
            ],
            "tags": ["pamban bridge", "rameswaram history", "indian railways", "telugu facts", "engineering"],
            "description": "1914 పాత పాంబన్ వంతెన నుండి 2025 కొత్త వర్టికల్ లిఫ్ట్ బ్రిడ్జి వరకు పూర్తి చరిత్ర & ఇంజనీరింగ్ విశేషాలు!",
        },
        "scene_cards": [
            {"tag": "LOCATION // RAMESWARAM", "headline_te": "సముద్రం మధ్యలో రైలు వంతెన", "sub_en": "BAY OF BENGAL · INDIA'S FIRST SEA BRIDGE", "split": False},
            {"tag": "ARCHIVAL RECORD // 1914", "headline_te": "143 రాతి స్తంభాల నిర్మాణం", "sub_en": "2.06 KM LENGTH · BUILT BY BRITISH ENGINEERS", "split": True},
            {"tag": "MECHANICAL WONDER", "headline_te": "చేత్తో తిప్పే షెర్జర్ రోలింగ్ లిఫ్ట్", "sub_en": "MANUAL BASCULE SPAN FOR SHIPS", "split": False},
            {"tag": "NEW VERTICAL LIFT // 2025", "headline_te": "5 నిమిషాల్లో 17 మీటర్లు పైకి", "sub_en": "AUTOMATED ELECTRO-MECHANICAL SENSORS", "split": True},
        ],
    },
    {
        "id": "doc_konark_sun_temple_clock",
        "category": "trending_devotional",
        "gps": "19.8876° N, 86.0945° E",
        "location_en": "KONARK · ODISHA · BUILT 1250 AD",
        "wiki_slug": "Konark_Sun_Temple",
        "search_query": "Konark Sun Temple chariot wheel stone carving",
        "bgm_mood": "devotional_warm",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "800 ఏళ్ల క్రితమే ఒక్క నిమిషం కూడా తప్పులేకుండా టైమ్ చెప్పే రాతి గడియారం!",
            "title": "కోణార్క్ సూర్య దేవాలయ రహస్యం: రథం చక్రాలు, అయస్కాంత శిఖరపు నిజం!",
            "lines": [
                "ఒడిశాలోని కోణార్క్ సూర్య దేవాలయాన్ని 13వ శతాబ్దంలో గంగ వంశపు రాజు నరసింహదేవుడు నిర్మించాడు.",
                "ఈ ఆలయం మొత్తం ఏడు గుర్రాలు లాగుతున్న సూర్యభగవానుడి భారీ 24 చక్రాల రథం ఆకారంలో ఉంటుంది.",
                "ప్రతి రాతి చక్రం ఒక కచ్చితమైన సన్‌డయల్ గడియారం — సూర్యకిరణాల నీడను బట్టి ఇవాళ్టికీ సరిగ్గా నిమిషాల టైమ్ చెబుతుంది!",
                "పురాణ గాథల ప్రకారం, ఆలయ శిఖరం వద్ద 52 టన్నుల భారీ అయస్కాంతం ఉండేది — దాని వల్లే విగ్రహం గాల్లో తేలేదంటారు.",
                "సముద్రంలో వెళ్లే ఓడల దిక్సూచి కంపాస్‌లు ఆ అయస్కాంతం వల్ల తప్పు దారి చూపడంతో దానిని తొలగించారనే కథనం ఉంది.",
                "ప్రతి చక్రంపై చెక్కిన శిల్పాలు 800 ఏళ్ల నాటి భారతీయ ఖగోళ శాస్త్ర మేధస్సుకు సజీవ సాక్ష్యాలుగా నిలుస్తాయి!"
            ],
            "tags": ["konark sun temple", "ancient indian science", "sundial wheel", "telugu temples"],
            "description": "కోణార్క్ సూర్య దేవాలయపు 24 చక్రాల సన్‌డయల్ గడియారం & చరిత్ర వెనుక అసలు నిజం!",
        },
        "scene_cards": [
            {"tag": "HERITAGE TEMPLE // 1250 AD", "headline_te": "కోణార్క్ సూర్య దేవాలయం", "sub_en": "UNESCO WORLD HERITAGE · PURI COAST", "split": False},
            {"tag": "ASTRONOMICAL CLOCK", "headline_te": "సూర్యరశ్మితో నడిచే రాతి చక్రం", "sub_en": "24 WHEELS · ACCURATE SUNDIAL DESIGN", "split": True},
            {"tag": "MAGNETIC LEGEND", "headline_te": "52 టన్నుల అయస్కాంత రహస్యం", "sub_en": "SHIP COMPASS ANOMALY LORE", "split": False},
            {"tag": "KALINGA ARCHITECTURE", "headline_te": "ఏడు అశ్వాల దివ్య రథం", "sub_en": "ENGINEERING OF ANCIENT INDIA", "split": True},
        ],
    },
    {
        "id": "doc_kailasa_temple_ellora",
        "category": "trending_devotional",
        "gps": "20.0238° N, 75.1790° E",
        "location_en": "ELLORA CAVES · MAHARASHTRA · 756 AD",
        "wiki_slug": "Kailasa_temple,_Ellora",
        "search_query": "Kailasa temple Ellora Caves monolith architecture",
        "bgm_mood": "devotional_warm",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "ఒక్క రాయిపై మరొక రాయి పెట్టకుండా ఏకంగా ఓ పర్వతాన్నే ఆలయంగా మలిచిన అద్భుతం!",
            "title": "ఎల్లోరా కైలాసనాథ ఆలయం: పైనుంచి కిందకు చెక్కిన ప్రపంచపు ఏకైక అద్భుతం!",
            "lines": [
                "సాధారణంగా ఏ ఆలయాన్నైనా పునాది నుంచి పైకి కడతారు — కానీ ఎల్లోరా కైలాస ఆలయాన్ని మాత్రం కొండ పైభాగం నుంచి కిందకు చెక్కారు!",
                "8వ శతాబ్దంలో రాష్ట్రకూట రాజు కృష్ణ-1 కాలంలో, ఏకంగా 4 లక్షల టన్నుల బసాల్ట్ రాయిని తొలగించి దీనిని మలిచారు.",
                "కేవలం సుత్తి, ఉలి మాత్రమే వాడి ఒకే ఒక భారీ కొండరాయిలో రెండు అంతస్తుల కోటలాంటి ఆలయాన్ని చెక్కడం ఊహకందని విషయం.",
                "ఒక్క ఉలి దెబ్బ తప్పు పడినా ఆలయం మొత్తం దెబ్బతినే ఈ నిర్మాణాన్ని పద్దెనిమిది ఏళ్లలో పూర్తి చేశారు!",
                "ఆధునిక క్రేన్లు, లేజర్లు లేని కాలంలోనే అంత నిఖార్సైన గణిత కొలతలు ఎలా సాధ్యమయ్యాయో ఇంజనీర్లు సైతం తేల్చలేకపోతున్నారు.",
                "భారతదేశపు ఈ ఏకశిలా అద్భుతం మానవ సృజనాత్మకతకు ప్రపంచంలోని ఎనిమిదో వింతగా నిలుస్తుంది!"
            ],
            "tags": ["ellora kailasa temple", "monolith temple", "indian architecture", "telugu history"],
            "description": "పైనుంచి కిందకు ఒకే కొండను చెక్కి నిర్మించిన ఎల్లోరా కైలాసనాథ ఆలయ పూర్తి చరిత్ర!",
        },
        "scene_cards": [
            {"tag": "MONOLITH WONDER // 756 AD", "headline_te": "కొండ పైనుంచి కిందకు చెక్కిన ఆలయం", "sub_en": "CAVE 16 · ELLORA · RASHTRAKUTA DYNASTY", "split": False},
            {"tag": "400,000 TONS CARVED", "headline_te": "ఒకే శిలలో రెండు అంతస్తులు", "sub_en": "SINGLE BASALT ROCK · ZERO MORTAR", "split": True},
            {"tag": "MASTER SCULPTORS", "headline_te": "18 ఏళ్ల నిరంతర శిల్ప యజ్ఞం", "sub_en": "CHISEL & HAMMER PRECISION", "split": False},
            {"tag": "ARCHITECTURAL LEGACY", "headline_te": "ఆధునిక సైన్స్‌కు అంతుచిక్కని కొలతలు", "sub_en": "WORLD HERITAGE MONUMENT", "split": True},
        ],
    },
    {
        "id": "doc_rani_ki_vav_stepwell",
        "category": "history",
        "gps": "23.8589° N, 72.1016° E",
        "location_en": "PATAN · GUJARAT · 11TH CENTURY",
        "wiki_slug": "Rani_ki_vav",
        "search_query": "Rani ki vav Patan Gujarat stepwell architecture",
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "భూమి లోపల ఏడు అంతస్తుల రహస్య జల దేవాలయం — వందల ఏళ్లు ఇసుకలో దాగివుంది!",
            "title": "రాణి కీ వావ్ చరిత్ర: భూగర్భంలో ఏడు అంతస్తుల రాతి జలమందిరం!",
            "lines": [
                "గుజరాత్‌లోని పటాన్ నగరంలో రాణి ఉదయమతి తన భర్త రాజు భీమదేవుడి జ్ఞాపకార్థం 11వ శతాబ్దంలో ఈ కట్టడాన్ని నిర్మించింది.",
                "బయటి నుంచి చూస్తే నేల సమతలంగా కనిపిస్తుంది కానీ, లోపలికి వెళ్తే ఏడు అంతస్తుల లోతైన భూగర్భ ఆలయం దర్శనమిస్తుంది.",
                "నీటిని గౌరవించే తలకిందుల ఆలయంగా దీనిని రూపొందించి, గోడలపై ఐదు వందలకు పైగా దేవతా శిల్పాలను చెక్కారు.",
                "సరస్వతి నది వరదల వల్ల వందల ఏళ్ల పాటు ఈ మొత్తం కట్టడం ఇసుక కింద పూర్తిగా కూరుకుపోయి మాయమైంది.",
                "1960 దశకంలో ఆర్కియాలజీ తవ్వకాల్లో మళ్లీ బయటపడినప్పుడు, ఒక్క శిల్పం కూడా చెక్కుచెదరకపోవడం చూసి లోకం ఆశ్చర్యపోయింది.",
                "నేడు భారతీయ వంద రూపాయల నోటు వెనుక మన చారిత్రక గౌరవానికి చిహ్నంగా ఇదే రాణి కీ వావ్ మెరుస్తోంది!"
            ],
            "tags": ["rani ki vav", "stepwell india", "100 rupee note monument", "telugu history"],
            "description": "వంద రూపాయల నోటు వెనుక ఉన్న రాణి కీ వావ్ భూగర్భ మెట్ల బావి అసలు చరిత్ర తెలుసుకోండి!",
        },
        "scene_cards": [
            {"tag": "SUBTERRANEAN WONDER", "headline_te": "భూమి లోపల 7 అంతస్తుల ఆలయం", "sub_en": "PATAN · SOLANKI DYNASTY · 1063 AD", "split": False},
            {"tag": "BURIED IN SILT", "headline_te": "శతాబ్దాలుగా ఇసుకలో మాయమైన నిధి", "sub_en": "REDESCOVERED BY ASI EXCAVATION", "split": True},
            {"tag": "500+ SCULPTURES", "headline_te": "తలకిందుల ఆలయ రూపకల్పన", "sub_en": "WATER SANCTUARY ARCHITECTURE", "split": False},
            {"tag": "NATIONAL PRIDE", "headline_te": "100 రూపాయల నోటుపై చారిత్రక చిహ్నం", "sub_en": "UNESCO WORLD HERITAGE SITE", "split": True},
        ],
    },
    {
        "id": "doc_modhera_sun_temple_stepwell",
        "category": "trending_devotional",
        "gps": "23.5835° N, 72.1328° E",
        "location_en": "MODHERA · GUJARAT · 1026 AD",
        "wiki_slug": "Sun_Temple,_Modhera",
        "search_query": "Sun Temple Modhera Gujarat Surya Kund architecture",
        "bgm_mood": "devotional_warm",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "సంవత్సరంలో సరిగ్గా రెండు రోజులే సూర్యకిరణం నేరుగా గర్భగుడిలోకి వెళ్లే అద్భుత ఆలయం!",
            "title": "మొధేరా సూర్య దేవాలయం: 108 చిన్న కోవెలలతో నిర్మించిన ఖగోళ అద్భుతం!",
            "lines": [
                "క్రీస్తుశకం 1026లో సోలంకీ రాజు భీమదేవుడు నిర్మించిన మొధేరా సూర్య దేవాలయం భారతీయ ఖగోళ గణితానికి నిలువెత్తు సాక్ష్యం.",
                "ఈ ఆలయ కట్టడాన్ని కర్కాటక రేఖకు అనుగుణంగా అద్భుతమైన కోణంలో నిర్మించారు.",
                "ప్రతి ఏటా మార్చి 21 మరియు సెప్టెంబర్ 21 విషువత్తు రోజుల్లో, ఉదయపు తొలి సూర్యకిరణం నేరుగా గర్భగుడి విగ్రహాన్ని తాకుతుంది!",
                "ఆలయ ముందుభాగంలో ఉన్న సూర్యకుండం కోనేరు చుట్టూ 108 చిన్న రాతి ఆలయాలు ఒక జామెట్రీ నమూనాలో ఉంటాయి.",
                "గోడలపై 52 స్తంభాలు ఏడాదిలో ఉన్న 52 వారాలకు ప్రతీకలుగా అద్భుతంగా చెక్కబడ్డాయి.",
                "వెయ్యేళ్ల క్రితమే కాలచక్రాన్ని, భూమి భ్రమణాన్ని ఇంత ఖచ్చితంగా లెక్కించిన మన శిల్పుల జ్ఞానం అద్వితీయం!"
            ],
            "tags": ["modhera sun temple", "ancient astronomy", "indian temples", "telugu heritage"],
            "description": "మొధేరా సూర్య దేవాలయంలో సూర్యకిరణాలు గర్భగుడిని తాకే ఖగోళ గణితం వెనుక చరిత్ర!",
        },
        "scene_cards": [
            {"tag": "SOLAR ALIGNMENT // 1026 AD", "headline_te": "గర్భగుడిని తాకే తొలి సూర్యకిరణం", "sub_en": "TROPIC OF CANCER ALIGNMENT", "split": False},
            {"tag": "SURYA KUND TANK", "headline_te": "కోనేరు చుట్టూ 108 చిన్న ఆలయాలు", "sub_en": "SACRED GEOMETRIC STEP-TANK", "split": True},
            {"tag": "52 PILLARS = 52 WEEKS", "headline_te": "స్తంభాల్లో దాగివున్న కాల గణితం", "sub_en": "SOLANKI ERA MASTERPIECE", "split": False},
            {"tag": "ETERNAL HERITAGE", "headline_te": "వెయ్యేళ్ల నాటి ఖగోళ శాస్త్ర సాక్ష్యం", "sub_en": "MODHERA · MEHSANA DISTRICT", "split": True},
        ],
    },
    {
        "id": "doc_nalanda_ancient_university",
        "category": "history",
        "gps": "25.1357° N, 85.4433° E",
        "location_en": "NALANDA · BIHAR · 427 AD – 1193 AD",
        "wiki_slug": "Nalanda_mahavihara",
        "search_query": "Nalanda Mahavihara ruins ancient university Bihar",
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "ఆరు నెలల పాటు నిరంతరంగా మండిపోయిన 90 లక్షల పుస్తకాల మహా గ్రంథాలయం!",
            "title": "నలందా విశ్వవిద్యాలయం అసలు చరిత్ర: ప్రపంచానికి చదువు చెప్పిన భారతదేశం!",
            "lines": [
                "ఆక్స్‌ఫర్డ్, కేంబ్రిడ్జ్ పుట్టకముందే క్రీస్తుశకం ఐదో శతాబ్దంలో బీహార్‌లో నలందా మహావిహార విశ్వవిద్యాలయం వెలిసింది.",
                "చైనా, జపాన్, టిబెట్, గ్రీస్ దేశాల నుంచి పది వేల మంది విద్యార్థులు ఇక్కడికి ఉచితంగా విద్య నేర్చుకోవడానికి వచ్చేవారు.",
                "అక్కడి 'ధర్మగంజ' అనే తొమ్మిది అంతస్తుల లైబ్రరీలో ఖగోళ శాస్త్రం, వైద్యం, గణితంపై తొంభై లక్షలకు పైగా తాళపత్ర గ్రంథాలు ఉండేవి.",
                "లోపలికి ప్రవేశం దొరకడం చాలా కష్టం — పండితుడు అడిగే క్లిష్ట ప్రశ్నలకు సరిగ్గా బదులిచ్చిన వారికే సీటు దక్కేది!",
                "1193లో జరిగిన దండయాత్రలో ఈ అమూల్యమైన జ్ఞాన భాండాగారానికి నిప్పు పెట్టగా, ఆ పుస్తకాలు మూడు నుండి ఆరు నెలలు మండిపోయాయంటారు.",
                "ఆ మంటల్లో కాలిపోయిన లక్షలాది గ్రంథాలు మిగిలివుంటే, మానవ నాగరికత ఎన్నో శతాబ్దాలు ముందే ఉండేదని చరిత్రకారులు చెబుతారు!"
            ],
            "tags": ["nalanda university", "ancient indian history", "dharmaganja library", "telugu history"],
            "description": "ప్రపంచపు తొలి రెసిడెన్షియల్ విశ్వవిద్యాలయం నలందా వైభవం మరియు విధ్వంసం వెనుక అసలు చరిత్ర.",
        },
        "scene_cards": [
            {"tag": "WORLD'S FIRST UNI // 427 AD", "headline_te": "10,000 మంది విద్యార్థుల నలందా", "sub_en": "GUPTA EMPIRE · KUMARAGUPTA I", "split": False},
            {"tag": "DHARMAGANJA LIBRARY", "headline_te": "90 లక్షల తాళపత్ర గ్రంథాల నిధి", "sub_en": "9-STOREY ARCHIVAL KNOWLEDGE CENTER", "split": True},
            {"tag": "STRICT ENTRANCE EXAM", "headline_te": "ద్వార పండితుల కఠిన పరీక్ష", "sub_en": "MERIT SCHOLARSHIP SYSTEM", "split": False},
            {"tag": "ARCHIVAL LOSS // 1193", "headline_te": "నెలల తరబడి మండిన జ్ఞాన భాండాగారం", "sub_en": "UNESCO ANCIENT UNIVERSITY RUINS", "split": True},
        ],
    },
    {
        "id": "doc_thanjavur_monolith_vimana",
        "category": "trending_devotional",
        "gps": "10.7828° N, 79.1318° E",
        "location_en": "THANJAVUR · TAMIL NADU · 1010 AD",
        "wiki_slug": "Brihadisvara_Temple",
        "search_query": "Brihadisvara Temple Thanjavur granite architecture",
        "bgm_mood": "devotional_warm",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "80 టన్నుల ఏకశిలను 216 అడుగుల ఆలయ గోపురం పైకి క్రేన్ లేకుండా ఎలా ఎత్తారు?",
            "title": "తంజావూరు బృహదీశ్వరాలయ చరిత్ర: సిమెంట్ లేని వెయ్యేళ్ల గ్రానైట్ అద్భుతం!",
            "lines": [
                "క్రీస్తుశకం 1010లో చోళ చక్రవర్తి రాజరాజ చోళుడు పూర్తిగా 1,30,000 టన్నుల గ్రానైట్ రాయితో తంజావూరు ఆలయాన్ని కట్టించాడు.",
                "ఒక్క చుక్క సున్నం లేదా సిమెంట్ వాడకుండా, రాళ్లను ఇంటర్‌లాకింగ్ పద్ధతిలో పజిల్‌లా అమర్చడం వల్లే వెయ్యేళ్లలో ఆరు భూకంపాలను తట్టుకుంది.",
                "ఈ ప్రాంతానికి వంద కిలోమీటర్ల దూరం వరకూ అసలు గ్రానైట్ కొండలే లేవు — మరి ఇంత భారీ రాళ్లు ఎక్కడి నుంచి వచ్చాయి?",
                "216 అడుగుల గోపురం పైన ఉన్న ఎనభై టన్నుల రాతి కలశాన్ని పైకి ఎత్తడానికి ఆరు కిలోమీటర్ల పొడవున ఇసుక వాలు మార్గాన్ని వేశారంటారు.",
                "ఆ ర్యాంప్ మీద ఏనుగుల సహాయంతో ఆ మహా శిలను నెమ్మదిగా పైకి చేర్చినట్లు చారిత్రక ఆధారాలు సూచిస్తున్నాయి.",
                "చోళ శిల్పుల అద్భుత గణిత ప్రణాళికకు నేటికీ తంజావూరు ఆలయం ప్రపంచ స్థాయి ఇంజనీరింగ్ స్మారకంగా నిలుస్తోంది!"
            ],
            "tags": ["brihadeeswara temple", "chola architecture", "thanjavur history", "telugu temples"],
            "description": "సిమెంట్ లేకుండా లక్ష టన్నుల గ్రానైట్‌తో కట్టిన తంజావూరు బృహదీశ్వర ఆలయ వెయ్యేళ్ల చరిత్ర.",
        },
        "scene_cards": [
            {"tag": "CHOLA HERITAGE // 1010 AD", "headline_te": "లక్ష టన్నుల గ్రానైట్ శివాలయం", "sub_en": "RAJARAJA CHOLA I · GREAT LIVING CHOLA TEMPLE", "split": False},
            {"tag": "80-TON CAPSTONE", "headline_te": "6 కిలోమీటర్ల రాంప్ ఇంజనీరింగ్", "sub_en": "216 FT VIMANA TOWER", "split": True},
            {"tag": "INTERLOCKING JOINTS", "headline_te": "సిమెంట్ లేని భూకంప రక్షణ", "sub_en": "GRAVITY-BALANCED STONE BLOCKS", "split": False},
            {"tag": "ETERNAL ART", "headline_te": "వెయ్యేళ్లుగా చెక్కుచెదరని అద్భుతం", "sub_en": "THANJAVUR · KAVERI DELTA", "split": True},
        ],
    },
    {
        "id": "doc_hampi_stone_chariot_heritage",
        "category": "history",
        "gps": "15.3350° N, 76.4600° E",
        "location_en": "HAMPI · KARNATAKA · VIJAYANAGARA EMPIRE",
        "wiki_slug": "Hampi",
        "search_query": "Hampi Vittala Temple stone chariot Karnataka",
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "50 రూపాయల నోటు మీద ఉన్న ఈ రాతి రథం నిజంగా తిరుగుతుందా?",
            "title": "హంపి విజయనగర వైభవం: కదిలే రాతి రథం & వీధుల్లో వజ్రాల వ్యాపారం!",
            "lines": [
                "16వ శతాబ్దంలో కృష్ణదేవరాయల విజయనగర సామ్రాజ్య రాజధాని హంపి ప్రపంచంలోనే రెండో అతిపెద్ద సంపన్న నగరం.",
                "విఠల ఆలయ ప్రాంగణంలో ఉన్న ఈ రాతి రథాన్ని చూస్తే ఒకే రాయిలా కనిపిస్తుంది కానీ అనేక గ్రానైట్ ముక్కలతో జోడించారు.",
                "ఒకప్పుడు ఈ రథం చక్రాలు యాక్సిల్‌పై తిరిగేలా రూపొందించారు — పర్యాటకుల తాకిడి వల్ల వాటిని తర్వాత స్థిరపరిచారు.",
                "పోర్చుగీసు యాత్రికుడు డొమింగో పేస్ తన డైరీలో హంపి బజార్లలో వజ్రాలు, ముత్యాలు ధాన్యపు రాశుల్లా అమ్మేవారని రాశాడు!",
                "ఆలయ మండపంలోని 56 సంగీత స్తంభాలను తట్టినప్పుడు, సప్తస్వరాల సంగీతం రాతి నుంచే స్పష్టంగా వినిపిస్తుంది.",
                "1565 తళ్ళికోట యుద్ధం తర్వాత శిథిలమైనా, హంపి శిలలు తెలుగు, కన్నడ స్వర్ణయుగపు చరిత్రను ఇప్పటికీ చెబుతూనే ఉన్నాయి!"
            ],
            "tags": ["hampi history", "vijayanagara empire", "stone chariot", "50 rupee note"],
            "description": "విజయనగర సామ్రాజ్య వైభవం, హంపి రాతి రథం మరియు సంగీత స్తంభాల వెనుక నిజమైన చరిత్ర.",
        },
        "scene_cards": [
            {"tag": "GOLDEN CAPITAL // 1509 AD", "headline_te": "రోమ్ కంటే సంపన్నమైన హంపి", "sub_en": "KRISHNADEVARAYA · TUNGABHADRA RIVER", "split": False},
            {"tag": "VITTALA STONE CHARIOT", "headline_te": "యాక్సిల్‌పై తిరిగే గ్రానైట్ చక్రాలు", "sub_en": "FEATURED ON ₹50 INDIAN NOTE", "split": True},
            {"tag": "ACOUSTIC PILLARS", "headline_te": "రాతిలో పలికే సప్తస్వరాలు", "sub_en": "56 SAREGAMA CARVED COLUMNS", "split": False},
            {"tag": "ARCHIVAL LEGACY", "headline_te": "భారత నాగరికతకు సజీవ స్మారకం", "sub_en": "UNESCO HERITAGE GROUP OF MONUMENTS", "split": True},
        ],
    },
    {
        "id": "doc_isro_sriharikota_launch_pad",
        "category": "trending_news",
        "gps": "13.7259° N, 80.2266° E",
        "location_en": "SRIHARIKOTA · ANDHRA PRADESH · ISRO",
        "wiki_slug": "Satish_Dhawan_Space_Centre",
        "search_query": "ISRO PSLV GSLV launch Sriharikota Satish Dhawan Space Centre",
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "భారత్ తన రాకెట్లన్నీ ఆంధ్రప్రదేశ్‌లోని ఈ చిన్న ద్వీపం నుంచే ఎందుకు ప్రయోగిస్తుంది?",
            "title": "శ్రీహరికోట రాకెట్ రహస్యం: ఇస్రో ప్రయోగాలకు ప్రపంచమంతా ఎందుకు అసూయపడుతోంది?",
            "lines": [
                "ఇస్రో చేపట్టే చంద్రయాన్, మంగళయాన్, ఆదిత్య-ఎల్1 లాంటి ప్రతి చారిత్రాత్మక మిషన్ ఆంధ్రప్రదేశ్‌లోని శ్రీహరికోట నుంచే ఆకాశంలోకి ఎగురుతుంది.",
                "దీనికి ప్రధానమైన భౌతిక శాస్త్ర కారణం — భూమి పడమర నుంచి తూర్పుకు తిరగడం!",
                "భూమధ్యరేఖకు దగ్గరగా, తూర్పు తీరంలో ఉండటం వల్ల రాకెట్ ప్రయోగించిన వెంటనే భూమి భ్రమణ వేగం అదనపు బూస్ట్ ఇస్తుంది.",
                "ఒకవేళ ప్రయోగంలో ఏదైనా సాంకేతిక లోపం తలెత్తితే, ముందుగా ఉన్న బంగాళాఖాతం సముద్రం జనవాసాలకు రక్షణగా నిలుస్తుంది.",
                "సైకిల్ మీద రాకెట్ విడిభాగాలు మోసిన స్థాయి నుంచి, హాలీవుడ్ సినిమా ఖర్చు కంటే తక్కువతో మార్స్ మీదకు వెళ్లడం ఇస్రో గర్వకారణం!",
                "ప్రతి విజయం వెనుక మన శాస్త్రవేత్తల రాత్రింబవళ్ల కృషి, ఖచ్చితమైన గణితం ప్రపంచానికే ఆదర్శంగా నిలుస్తున్నాయి!"
            ],
            "tags": ["sriharikota isro", "andhra pradesh science", "rocket launch", "telugu space"],
            "description": "ఇస్రో రాకెట్లు శ్రీహరికోట నుంచే ఎందుకు ప్రయోగిస్తారో ఆ వెనుక ఉన్న సైన్స్ & చరిత్ర తెలుసుకోండి!",
        },
        "scene_cards": [
            {"tag": "SPACEPORT // ANDHRA PRADESH", "headline_te": "భారతదేశపు రాకెట్ ముఖద్వారం", "sub_en": "SATISH DHAWAN SPACE CENTRE · SHAR", "split": False},
            {"tag": "PHYSICS ADVANTAGE", "headline_te": "భూమి భ్రమణంతో అదనపు వేగం", "sub_en": "EASTWARD LAUNCH · EQUATORIAL BOOST", "split": True},
            {"tag": "HUMBLE BEGINNINGS", "headline_te": "సైకిల్ నుండి మార్స్ ఆర్బిటర్ దాకా", "sub_en": "ISRO ARCHIVAL EVOLUTION", "split": False},
            {"tag": "GLOBAL RECORD", "headline_te": "తక్కువ ఖర్చుతో విశ్వ విజయాలు", "sub_en": "CHANDRAYAAN · GAGANYAAN ERA", "split": True},
        ],
    },
    {
        "id": "doc_charminar_secret_history",
        "category": "history",
        "gps": "17.3616° N, 78.4747° E",
        "location_en": "HYDERABAD · TELANGANA · BUILT 1591 AD",
        "wiki_slug": "Charminar",
        "search_query": "Charminar Hyderabad monument architecture minarets",
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "ప్లేగు మహమ్మారి నుంచి ప్రజలను కాపాడినందుకు కట్టిన 430 ఏళ్ల నాటి మహా కట్టడం!",
            "title": "చార్మినార్ అసలు చరిత్ర: నాలుగు మినార్లు & గోల్కొండ రహస్య సొరంగపు నిజం!",
            "lines": [
                "1591వ సంవత్సరంలో కుతుబ్ షాహీ పాలకుడు మహమ్మద్ కులీ కుతుబ్ షా హైదరాబాద్ నగరానికి పునాది వేస్తూ చార్మినార్ కట్టించాడు.",
                "అప్పటిలో నగరాన్ని వణికించిన భయంకర ప్లేగు వ్యాధి పూర్తిగా అంతమైనందుకు కృతజ్ఞతగా దీనిని నిర్మించినట్లు చరిత్ర చెబుతోంది.",
                "దాదాపు యాభై ఆరు మీటర్ల ఎత్తున్న నాలుగు మినార్లు సున్నపురాయి, గ్రానైట్ మరియు పాలరాతి గచ్చుతో ఎంతో దృఢంగా కట్టబడ్డాయి.",
                "చార్మినార్ నుంచి గోల్కొండ కోట వరకు అత్యవసర సమయంలో రాజులు తప్పించుకునేందుకు భూగర్భ సొరంగం ఉండేదనే ప్రచారం ఉంది.",
                "దీని పైభాగంలో చిన్న నాలుగు అంతస్తులు, అందమైన ఆర్చులు ఇండో-ఇస్లామిక్ కాకతీయ శైలి మిశ్రమానికి గుర్తుగా కనిపిస్తాయి.",
                "నేడు హైదరాబాద్ ఆత్మగా పిలిచే ఈ కట్టడం నాలుగు శతాబ్దాలుగా తెలుగు నేల సాంస్కృతిక ప్రతీకగా వెలుగుతోంది!"
            ],
            "tags": ["charminar history", "hyderabad heritage", "telangana monuments", "telugu history"],
            "description": "1591లో చార్మినార్ ఎందుకు కట్టారు? దాని నిర్మాణ శైలి & చరిత్ర విశేషాలు తెలుసుకోండి!",
        },
        "scene_cards": [
            {"tag": "MONUMENT // EST. 1591 AD", "headline_te": "మహమ్మారి అంతానికి స్మారక చిహ్నం", "sub_en": "FOUNDATION OF HYDERABAD CITY", "split": False},
            {"tag": "4 GRAND MINARETS", "headline_te": "56 మీటర్ల ఇండో-పర్షియన్ శైలి", "sub_en": "GRANITE, LIME MORTAR & MARBLE", "split": True},
            {"tag": "GOLCONDA LEGEND", "headline_te": "రహస్య సొరంగ మార్గపు కథనాలు", "sub_en": "QUTB SHAHI ERA ARCHIVES", "split": False},
            {"tag": "CITY HEARTBEAT", "headline_te": "430 ఏళ్ల హైదరాబాద్ సాంస్కృతిక ప్రతీక", "sub_en": "OLD CITY · TELANGANA HERITAGE", "split": True},
        ],
    },
    {
        "id": "doc_ajanta_caves_ancient_paintings",
        "category": "history",
        "gps": "20.5519° N, 75.7033° E",
        "location_en": "AJANTA CAVES · MAHARASHTRA · 200 BC – 480 AD",
        "wiki_slug": "Ajanta_Caves",
        "search_query": "Ajanta Caves paintings sculpture ancient India",
        "bgm_mood": "mystery_pulse",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "1,500 ఏళ్లు చీకటి గుహల్లో దాగినా ఒక్క రంగు కూడా వెలిసిపోని చిత్రాలు!",
            "title": "అజంతా గుహల అద్భుతం: 1819లో పులి వేటకు వెళ్లిన ఆఫీసర్ కనుగొన్న నిధి!",
            "lines": [
                "వందల ఏళ్ల పాటు అడవి తీగల మధ్య మాయమైన అజంతా గుహలను 1819లో జాన్ స్మిత్ అనే బ్రిటిష్ ఆఫీసర్ పులి వేటలో అనుకోకుండా చూశాడు.",
                "వాఘోరా నది గుర్రపు నాడా ఆకారపు కొండ చరియల్లో దాదాపు ముప్పై రాతి గుహలను క్రీస్తుపూర్వం 200 నుంచే మలిచారు.",
                "అప్పట్లో కరెంట్ లేని చీకటి గుహల్లో, బయటి నుంచి అద్దాలతో సూర్యకాంతిని లోపలికి పరావర్తనం చేసి బౌద్ధ కళాకారులు చిత్రాలు గీశారు!",
                "లాపిస్ లాజులీ రత్నాలు, సహజ ఆకుపసర్లు, ఖనిజ రంగులతో వేసిన చిత్రాలు 1,500 ఏళ్ల తర్వాత కూడా మెరుస్తూనే ఉన్నాయి.",
                "ఆ చిత్రాల్లోని శాతవాహన మరియు వాకాటక కాలపు మనుషుల హావభావాలు, వేషధారణలు నేటి ఫోటోగ్రఫీలా ఎంతో సజీవంగా ఉంటాయి.",
                "చరిత్ర మర్చిపోయినా, ఈ సహజ కళాఖండాలు ప్రాచీన భారత చిత్రకళా శిఖరంగా నేటికీ లోకాన్ని కట్టిపడేస్తున్నాయి!"
            ],
            "tags": ["ajanta caves history", "ancient indian art", "satavahana art", "telugu history"],
            "description": "1819లో పులి వేటలో దొరికిన అజంతా గుహలు & వెలిసిపోని సహజ రంగుల వెనుక రహస్యం.",
        },
        "scene_cards": [
            {"tag": "REDISCOVERED // 1819 AD", "headline_te": "పులి వేటలో బయటపడ్డ గుహలు", "sub_en": "JOHN SMITH · WAGHORA RIVER GORGE", "split": False},
            {"tag": "NATURAL PIGMENTS", "headline_te": "1500 ఏళ్లైనా చెదరని ఖనిజ రంగులు", "sub_en": "LAPIS LAZULI & PLANT EXTRACTS", "split": True},
            {"tag": "SUNLIGHT MIRRORS", "headline_te": "సూర్యకాంతిని వంచి గీసిన చిత్రాలు", "sub_en": "SATAVAHANA & VAKATAKA MASTERWORK", "split": False},
            {"tag": "LIVING FRESCOES", "headline_te": "భారతీయ చిత్రకళకు సజీవ స్మారకం", "sub_en": "30 ROCK-CUT BUDDHIST MONUMENTS", "split": True},
        ],
    },
    {
        "id": "doc_ramanujan_infinity_man",
        "category": "trending_facts",
        "gps": "10.9601° N, 79.3845° E",
        "location_en": "KUMBAKONAM · TAMIL NADU · 1887–1920",
        "wiki_slug": "Srinivasa_Ramanujan",
        "search_query": "Srinivasa Ramanujan mathematics notebook Trinity College",
        "bgm_mood": "mystery_pulse",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "చాక్‌పీస్ డబ్బులు లేక స్లేట్ మీద తుడిచేస్తూ 3,900 అద్భుత సూత్రాలు రాసిన భారతీయుడు!",
            "title": "శ్రీనివాస రామానుజన్ మాయాజాలం: కలలో దేవత చెప్పే గణిత సూత్రాల నిజం!",
            "lines": [
                "కుంభకోణంలోని చిన్న ఇంట్లో పేదరికంతో పెరిగిన రామానుజన్, కళాశాలలో గణితం తప్ప మిగిలిన సబ్జెక్టుల్లో ఫెయిల్ అయ్యాడు!",
                "కాగితం కొనే స్థోమత లేక పలక మీద లెక్కలు రాసి, మోచేతితో తుడిచేస్తూ వేలాది కొత్త సిద్ధాంతాలను సృష్టించాడు.",
                "1913లో అతను కేంబ్రిడ్జ్ ప్రొఫెసర్ జి.హెచ్. హార్డీకి పంపిన తొమ్మిది పేజీల ఉత్తరం ప్రపంచ గణిత శాస్త్రాన్నే కదిలించింది.",
                "నామగిరి అమ్మవారు తన కలలో కనిపించి అనంత శ్రేణుల సూత్రాలను గీస్తారని రామానుజన్ విశ్వాసంతో చెప్పేవాడు.",
                "32 ఏళ్ల చిన్న వయసులోనే చనిపోయే ముందు రాసిన 'లాస్ట్ నోట్‌బుక్' లోని సూత్రాలను ఇప్పుడు బ్లాక్‌హోల్స్, కృష్ణబిలాల అధ్యయనంలో వాడుతున్నారు!",
                "డిగ్రీ సర్టిఫికెట్లు లేకపోయినా, అసలైన మేధస్సు ప్రపంచాన్ని ఎలా శాసించగలదో రామానుజన్ జీవితమే నిరూపించింది!"
            ],
            "tags": ["srinivasa ramanujan", "indian scientist", "mathematics history", "telugu biography"],
            "description": "పేదరికం నుంచి కేంబ్రిడ్జ్ వరకు ఎదిగిన గణిత మేధావి శ్రీనివాస రామానుజన్ నిజ జీవిత చరిత్ర.",
        },
        "scene_cards": [
            {"tag": "BIOGRAPHY // 1887–1920", "headline_te": "స్లేట్ మీదే 3,900 సిద్ధాంతాలు", "sub_en": "KUMBAKONAM · TRINITY COLLEGE", "split": False},
            {"tag": "THE 1913 LETTER", "headline_te": "కేంబ్రిడ్జ్ ప్రొఫెసర్‌ను కదిలించిన 9 పేజీలు", "sub_en": "G.H. HARDY & RAMANUJAN ARCHIVE", "split": True},
            {"tag": "LOST NOTEBOOK // 1976", "headline_te": "బ్లాక్‌హోల్స్‌లో వాడుతున్న మాక్-థీటా ఫంక్షన్", "sub_en": "MOCK THETA FUNCTIONS · ASTROPHYSICS", "split": False},
            {"tag": "IMMORTAL GENIUS", "headline_te": "అనంతాన్ని తెలిసిన భారతీయ మేధావి", "sub_en": "THE MAN WHO KNEW INFINITY", "split": True},
        ],
    },
    {
        "id": "doc_kakatiya_thoomu_irrigation",
        "category": "history",
        "gps": "17.9570° N, 79.5960° E",
        "location_en": "WARANGAL · KAKATIYA ERA · 12TH CENTURY",
        "wiki_slug": "Kakatiya_dynasty",
        "search_query": "Ramappa tank Pakhal lake Warangal Kakatiya irrigation bund sluice",
        "verified_urls": [
            "https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1501004318641-b39e6451bec6?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1080&h=1080&fit=crop",
            "https://upload.wikimedia.org/wikipedia/commons/4/4a/Fort_warangal11.jpg",
        ],
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "చెరువు మధ్యలో కనిపించే రెండు రాతి స్తంభాలు గుడి కాదు — 800 ఏళ్ల నాటి అద్భుతమైన వాటర్ ట్యాప్!",
            "title": "తెలుగు నేల చెరువుల తూము సైన్స్: కాకతీయులు కట్ట తెగకుండా నీరు ఎలా వదిలేవారు?",
            "lines": [
                "పంటలు ఎండిపోతున్నాయని చెరువు గట్టును తవ్వేస్తే నీటి ఉధృతికి మొత్తం మట్టి కట్టే కొట్టుకుపోతుంది!",
                "ఈ ప్రమాదాన్ని ఆపడానికే 800 ఏళ్ల క్రితం కాకతీయులు చెరువు అడుగు భాగంలో రాతి 'తూము' వ్యవస్థను కట్టారు.",
                "చెరువు లోపల నీటి అడుగున రాతి గొట్టం వేసి, దాని ద్వారా మట్టి కట్ట కింద నుంచి సురక్షితంగా పొలాల్లోకి నీరు పంపేవారు.",
                "నీటి మట్టం తగ్గినా లేదా పెరిగినా, పైనున్న రెండు రాతి స్తంభాల వద్ద ఉండే చెక్క ప్లగ్‌ను ఎత్తడం ద్వారా ఫ్లోను నియంత్రించేవారు.",
                "అదే సమయంలో ఒక చెరువు నిండితే, మత్తడి ద్వారా ఆటోమేటిక్‌గా పక్క చెరువు నిండే 'గొలుసుకట్టు' గొలుసు వ్యవస్థ వేశారు.",
                "ఎలాంటి మోటార్లు, కరెంట్ లేని కాలంలోనే గ్రావిటీ శక్తితో లక్షల ఎకరాలకు నీరు ఇచ్చిన తెలుగు ఇంజనీరింగ్ ఇది!"
            ],
            "tags": ["thoomu science", "kakatiya tanks", "ancient telugu engineering", "irrigation history"],
            "description": "చెరువు కట్ట తెగకుండా నీరు పంపే కాకతీయుల తూము మరియు గొలుసుకట్టు చెరువుల ఇంజనీరింగ్ సైన్స్!",
        },
        "scene_cards": [
            {"tag": "STEP 1 // THE PROBLEM", "headline_te": "కట్ట తవ్వితే చెరువు మొత్తం తెగిపోతుంది!", "sub_en": "HIGH WATER PRESSURE VS EARTHEN BUND", "split": False, "callout": "PRESSURE"},
            {"tag": "STEP 2 // UNDERGROUND PIPE", "headline_te": "కట్ట కింద నుంచి రాతి తూము గొట్టం", "sub_en": "SUBSURFACE STONE SLUICE CONDUIT", "split": True, "callout": "GRAVITY FLOW"},
            {"tag": "STEP 3 // CONTROL VALVE", "headline_te": "స్తంభాల మధ్య చెక్క ప్లగ్ నియంత్రణ", "sub_en": "ANCIENT FLOW REGULATOR PILLARS", "split": False, "callout": "NO MOTOR"},
            {"tag": "STEP 4 // CHAIN TANKS", "headline_te": "ఒక చెరువు నిండితే మరొక చెరువులోకి నీరు", "sub_en": "KAKATIYA CASCADING CHAIN SYSTEM", "split": True, "callout": "ZERO WASTE"},
        ],
    },
    {
        "id": "doc_one_acre_seven_incomes",
        "category": "trending_facts",
        "gps": "16.5062° N, 80.6480° E",
        "location_en": "ANDHRA & TELANGANA · INTEGRATED FARMING",
        "wiki_slug": "Integrated_farming",
        "search_query": "Integrated farming aquaculture duck farming horticulture India",
        "verified_urls": [
            "https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1548550023-2bdb3c5beed7?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1464226184884-fa280b87c399?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1516467508483-a7212febe31a?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1558642452-9d2a7deb7f62?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1080&h=1080&fit=crop",
        ],
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "కేవలం ఒకే ఎకరం పొలం నుంచి ఏడాది పొడవునా ఏడు రకాల ఆదాయాలు ఎలా వస్తాయి?",
            "title": "ఒక్క ఎకరంలో 7 ఆదాయాలు: పల్లెటూరిలో స్మార్ట్ ఇంటిగ్రేటెడ్ ఫార్మింగ్ సైన్స్!",
            "lines": [
                "ఒకే పంట వేసి నష్టపోయే బదులు, ఒక ఎకరం భూమిని ఐదు స్మార్ట్ పొరలుగా విభజిస్తే ఆదాయం ఏడు రెట్లు పెరుగుతుంది.",
                "మొదటి దశ — మూలలో తవ్విన చిన్న కుంటలో చేపల పెంపకం ద్వారా ఆరు నెలల్లోనే స్థిరమైన ఆదాయం వస్తుంది.",
                "రెండు & మూడు — ఆ కుంట పక్కనే బాతులు, నాటు కోళ్లను పెంచితే వాటి వ్యర్థాలు చేపలకు సహజ ఆహారంగా మారుతాయి!",
                "నాలుగు — చెరువు గట్ల మీదే బొప్పాయి, అరటి, మునగ లాంటి పండ్ల చెట్లు వేస్తే భూమి ఖాళీగా పోదు.",
                "ఐదు & ఆరు — ఆ పాడి పశువుల పేడతో బయోగ్యాస్ మరియు వర్మీ కంపోస్ట్ తయారు చేస్తే ఎరువుల ఖర్చు సున్నా అవుతుంది.",
                "ఏడు — చివరగా మిగిలిన మట్టి పై భాగంలో తేనెటీగల పెట్టెలు పెడితే పంటల పరాగసంపర్కం పెరిగి తేనె ఆదాయం అదనంగా వస్తుంది!"
            ],
            "tags": ["1 acre farming", "7 incomes farming", "smart agriculture telugu", "integrated farming"],
            "description": "ఒకే ఎకరం భూమిలో చేపలు, కోళ్లు, పండ్ల తోటలు, పాడి, తేనెటీగలతో 7 ఆదాయాలు పొందే ఇంటిగ్రేటెడ్ ఫార్మింగ్ మోడల్!",
        },
        "scene_cards": [
            {"tag": "INCOME 1 // AQUACULTURE", "headline_te": "1. చిన్న ఫార్మ్ పాండ్‌లో చేపల పెంపకం", "sub_en": "HIGH-DENSITY POND HARVEST", "split": False, "callout": "1/7 FISH"},
            {"tag": "INCOME 2–3 // POULTRY", "headline_te": "2 & 3. బాతులు, నాటు కోళ్ల సహజ చక్రం", "sub_en": "ZERO-FEED NATURAL SYMBIOSIS", "split": True, "callout": "3/7 EGGS"},
            {"tag": "INCOME 4–5 // ORCHARDS & DAIRY", "headline_te": "4 & 5. గట్లపై పండ్లు + పాడి వర్మీ కంపోస్ట్", "sub_en": "BUND UTILIZATION · ORGANIC MANURE", "split": False, "callout": "5/7 MILK"},
            {"tag": "INCOME 6–7 // BEEKEEPING", "headline_te": "6 & 7. బయోగ్యాస్ + తేనెటీగల పరాగసంపర్కం", "sub_en": "ZERO WASTE CIRCULAR FARM MODEL", "split": True, "callout": "7/7 HONEY"},
        ],
    },
    {
        "id": "doc_chenab_rail_bridge_arch",
        "category": "trending_facts",
        "gps": "33.1514° N, 74.8825° E",
        "location_en": "REASI · JAMMU & KASHMIR · 359 METERS HIGH",
        "wiki_slug": "Chenab_Rail_Bridge",
        "search_query": "Chenab Rail Bridge arch Jammu Kashmir construction",
        "verified_urls": [
            "https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1519817914152-22d216bb9170?w=1080&h=1080&fit=crop",
        ],
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "పారిస్ ఈఫిల్ టవర్ కంటే 35 మీటర్లు ఎత్తులో రైలు వెళ్లే ప్రపంచపు అద్భుత వంతెన!",
            "title": "చీనాబ్ రైల్వే బ్రిడ్జి సైన్స్: గంటకు 260 కి.మీ గాలిని, భూకంపాలను ఎలా తట్టుకుంటుంది?",
            "lines": [
                "జమ్మూ కశ్మీర్‌లోని చీనాబ్ నదిపై 359 మీటర్ల ఎత్తులో నిర్మించిన ఈ వంతెన ప్రపంచంలోనే ఎత్తైన రైల్వే ఆర్చ్ బ్రిడ్జి!",
                "రెండు కొండల మధ్య లోయలో బలమైన స్తంభాలు వేయడం అసాధ్యం కాబట్టి, ఇంజనీర్లు భారీ స్టీల్ ఆర్చ్ డిజైన్ చేశారు.",
                "ఆ వంపు ఆకారం రైలు బరువునంతా నేరుగా లోయ కిందకు కాకుండా, రెండు వైపులా ఉన్న దృఢమైన రాతి కొండల్లోకి పంపిస్తుంది!",
                "గంటకు 266 కిలోమీటర్ల భయంకర తుఫాను గాలులను తట్టుకోవడానికి ఉక్కు ముక్కలను మైనస్ 40 డిగ్రీల కోల్డ్ టెస్ట్ చేశారు.",
                "ఆర్చ్ నిర్మాణం కోసం నదికి రెండు వైపులా ప్రపంచపు పొడవైన కేబుల్ క్రేన్లు కట్టి ఆకాశంలోనే ఉక్కు భాగాలను కలిపారు.",
                "జోన్-5 భూకంపాలను, భారీ పేలుళ్లను కూడా తట్టుకునేలా నిర్మించిన భారతీయ ఇంజనీరింగ్ సత్తా ప్రపంచానికే ఆదర్శం!"
            ],
            "tags": ["chenab bridge", "indian railways engineering", "tallest rail bridge", "telugu facts"],
            "description": "ఈఫిల్ టవర్ కంటే ఎత్తైన చీనాబ్ రైల్వే వంతెన ఆర్చ్ ఫిజిక్స్ & భూకంప నిరోధక టెక్నాలజీ!",
        },
        "scene_cards": [
            {"tag": "STEP 1 // EXTREME HEIGHT", "headline_te": "నదికి 359 మీటర్ల ఎత్తులో వంతెన", "sub_en": "35M TALLER THAN EIFFEL TOWER", "split": False, "callout": "359M HIGH"},
            {"tag": "STEP 2 // ARCH PHYSICS", "headline_te": "లోయలో పిల్లర్ లేని ఉక్కు వంపు బలం", "sub_en": "WEIGHT TRANSFERRED TO MOUNTAIN FLANKS", "split": True, "callout": "ARCH LOAD"},
            {"tag": "STEP 3 // WIND & QUAKE TEST", "headline_te": "266 కి.మీ గాలులు, జోన్-5 భూకంప రక్షణ", "sub_en": "BLAST-PROOF STEEL TRUSS", "split": False, "callout": "266 KM/H"},
            {"tag": "STEP 4 // CABLE CRANES", "headline_te": "ఆకాశంలో రెండు వైపుల నుంచి జతచేసిన ఆర్చ్", "sub_en": "WORLD RECORD RAIL ENGINEERING", "split": True, "callout": "1,315M LONG"},
        ],
    },
    {
        "id": "doc_kaleshwaram_lift_irrigation",
        "category": "trending_news",
        "gps": "18.8110° N, 79.9070° E",
        "location_en": "TELANGANA · WORLD'S LARGEST LIFT IRRIGATION",
        "wiki_slug": "Kaleshwaram_Lift_Irrigation_Project",
        "search_query": "Kaleshwaram Lift Irrigation pump house barrage Telangana",
        "verified_urls": [
            "https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1501004318641-b39e6451bec6?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1080&h=1080&fit=crop",
        ],
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "ఎప్పుడూ కిందకు ప్రవహించే నదిని ఏకంగా 618 మీటర్లు పైకి ఎత్తే భారతీయ సైన్స్!",
            "title": "నదిని వెనక్కి పంపే భారీ పంపులు: లిఫ్ట్ ఇరిగేషన్ అసలు ఎలా పనిచేస్తుంది?",
            "lines": [
                "సాధారణంగా నదులు ఎత్తైన కొండల నుంచి సముద్రం వైపు కిందకు ప్రవహిస్తాయి — కానీ ఎత్తులో ఉన్న పొలాలకు నీరు ఎలా వెళ్తుంది?",
                "గోదావరి నీటిని సముద్ర మట్టం నుంచి ఏకంగా 618 మీటర్ల ఎత్తుకు తీసుకువెళ్లడానికి దశలవారీ 'మెగా పంప్ హౌస్‌లు' నిర్మించారు.",
                "మొదట బ్యారేజీలో నీటిని ఆపి, భూగర్భ సొరంగాల ద్వారా జంబో పంపుల దగ్గరికి గ్రావిటీతో పంపిస్తారు.",
                "అక్కడ ఉన్న ఒక్కో మెగావాట్ మోటార్ సెకనుకు వేలాది లీటర్ల నీటిని భారీ పైపుల ద్వారా ఎత్తైన రిజర్వాయర్లలోకి తోడుతుంది!",
                "ప్రతి దశలోనూ నీటి పీడనాన్ని సమం చేయడానికి సర్జ్ పూల్స్ అనే రక్షణ గదులను భూమి లోపలే మలిచారు.",
                "ఇలా 1,800 కిలోమీటర్ల కాలువల నెట్‌వర్క్ ద్వారా ఎండిపోయిన చెరువులను సైతం ఏడాది పొడవునా నింపగలుగుతున్నారు!"
            ],
            "tags": ["lift irrigation science", "kaleshwaram engineering", "telangana rivers", "telugu tech"],
            "description": "గ్రావిటీకి వ్యతిరేకంగా నది నీటిని వందల మీటర్ల ఎత్తుకు ఎత్తే లిఫ్ట్ ఇరిగేషన్ ఇంజనీరింగ్ సైన్స్!",
        },
        "scene_cards": [
            {"tag": "STEP 1 // GRAVITY CAPTURE", "headline_te": "బ్యారేజీ నుంచి భూగర్భ సొరంగంలోకి నీరు", "sub_en": "BARRAGE TO UNDERGROUND TUNNELS", "split": False, "callout": "STAGE 1", "arrow": "down"},
            {"tag": "STEP 2 // SURGE POOLS", "headline_te": "నీటి పీడనాన్ని తగ్గించే భూగర్భ ట్యాంకులు", "sub_en": "HYDRODYNAMIC SURGE CHAMBERS", "split": True, "callout": "PRESSURE SAFE", "arrow": "right"},
            {"tag": "STEP 3 // MEGA PUMPS", "headline_te": "618 మీటర్ల ఎత్తుకు నీటిని ఎత్తే మోటార్లు", "sub_en": "MULTI-STAGE PUMPING LIFT", "split": False, "callout": "618M LIFT", "arrow": "up"},
            {"tag": "STEP 4 // RESERVOIR CHAIN", "headline_te": "1,800 కి.మీ కాలువల ద్వారా చెరువుల భర్తీ", "sub_en": "REVIVING DRY AGRICULTURAL BASINS", "split": True, "callout": "IRRIGATION", "arrow": "right"},
        ],
    },
    {
        "id": "doc_atal_tunnel_himalayas",
        "category": "trending_news",
        "gps": "32.3642° N, 77.1436° E",
        "location_en": "ROHTANG PASS · 10,000 FT HIGH · 9.02 KM",
        "wiki_slug": "Atal_Tunnel",
        "search_query": "Atal Tunnel Rohtang Himachal highway engineering",
        "verified_urls": [
            "https://images.unsplash.com/photo-1519817914152-22d216bb9170?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=1080&h=1080&fit=crop",
        ],
        "bgm_mood": "heroic_tension",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "పది వేల అడుగుల మంచు కొండ లోపల 9 కిలోమీటర్ల హైవే ఎలా తవ్వారు?",
            "title": "అటల్ సొరంగం ఇంజనీరింగ్: హిమాలయాల లోపల జలపాతాన్ని జయించిన సైన్స్!",
            "lines": [
                "మంచు తుఫానుల వల్ల ప్రతి ఏటా ఆరు నెలలు రోడ్లు మూసుకుపోయే రోహ్‌తాంగ్ పాస్ కింద పదేళ్లు కష్టపడి 9 కిలోమీటర్ల అటల్ టన్నెల్ వేశారు.",
                "కొండను తవ్వుతున్నప్పుడు మధ్యలో ఉన్న 'సెరీ నాలా' జలపాతం నుంచి గంటకు 30 లక్షల లీటర్ల నీరు లోపలికి పోటెత్తింది!",
                "ప్రాజెక్ట్ ఆగిపోతుందని అందరూ భయపడ్డ వేళ, ఇంజనీర్లు ముందుగా గ్రౌటింగ్ పద్ధతితో రాతి పగుళ్లను రసాయన కాంక్రీటుతో మూసేశారు.",
                "మనుషుల ఊపిరి ఆడకుండా ఉండటానికి సొరంగం పైభాగంలో ప్రత్యేక సెమీ-ట్రాన్స్‌వర్స్ వెంటిలేషన్ పైపులు అమర్చారు.",
                "ప్రతి అర కిలోమీటరుకు అత్యవసర బయటకు వెళ్లే ఎమర్జెన్సీ టన్నెల్‌ను మెయిన్ రోడ్డు కిందనే సురక్షితంగా కట్టారు!",
                "ఒకప్పుడు 5 గంటలు పట్టే ప్రమాదకర పర్వత ప్రయాణాన్ని ఈ ఆధునిక టన్నెల్ కేవలం 15 నిమిషాలకు తగ్గించింది!"
            ],
            "tags": ["atal tunnel", "tunnel engineering", "himalayas", "indian infrastructure"],
            "description": "కొండ లోపలి జలపాతాన్ని ఆపి 10,000 అడుగుల ఎత్తులో నిర్మించిన అటల్ సొరంగపు ఇంజనీరింగ్ రహస్యం!",
        },
        "scene_cards": [
            {"tag": "STEP 1 // 10,000 FT CHALLENGE", "headline_te": "6 నెలలు మంచులో కప్పబడే పర్వత మార్గం", "sub_en": "ROHTANG PASS WINTER ISOLATION", "split": False, "callout": "10,000 FT"},
            {"tag": "STEP 2 // SERI NALA FLOOD", "headline_te": "తవ్వకంలో పోటెత్తిన భూగర్భ జలపాతం", "sub_en": "HIGH-PRESSURE GROUTING FIX", "split": True, "callout": "3M LITERS/HR"},
            {"tag": "STEP 3 // DUAL DECK SAFETY", "headline_te": "రోడ్డు కిందే రహస్య ఎమర్జెన్సీ టన్నెల్", "sub_en": "VENTILATION + ESCAPE CORRIDOR", "split": False, "callout": "500M EXITS"},
            {"tag": "STEP 4 // TIME SAVED", "headline_te": "5 గంటల ప్రయాణం కేవలం 15 నిమిషాలు!", "sub_en": "9.02 KM ENGINEERING TRIUMPH", "split": True, "callout": "15 MIN"},
        ],
    },
    {
        "id": "doc_aditya_l1_lagrange_point",
        "category": "trending_news",
        "gps": "15,00,000 KM FROM EARTH · L1",
        "location_en": "SUN-EARTH L1 POINT · ISRO MISSION",
        "wiki_slug": "Aditya-L1",
        "search_query": "Aditya-L1 ISRO PSLV sun corona spacecraft",
        "verified_urls": [
            "https://images.unsplash.com/photo-1532601224476-15c79f2f7a51?w=1080&h=1080&fit=crop",
            "https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=1080&h=1080&fit=crop",
        ],
        "bgm_mood": "mystery_pulse",
        "subtitle_mode": "kinetic_safe",
        "te": {
            "hook": "భూమికి 15 లక్షల కిలోమీటర్ల దూరంలో ఇస్రో రాకెట్ ఒక్క చుక్క ఇంధనం లేకుండా ఎలా ఆగుతుంది?",
            "title": "ఆదిత్య-L1 రహస్యం: సూర్యుడు – భూమి మధ్య ఉన్న అదృశ్య గ్రావిటీ పార్కింగ్ స్థలం!",
            "lines": [
                "సూర్యుడిని 24 గంటలూ ఆగకుండా అధ్యయనం చేయడానికి ఇస్రో పంపిన ఆదిత్య-L1 ఉపగ్రహం ఎల్1 అనే ప్రత్యేక ప్రాంతంలో నిలిచింది.",
                "ఎల్1 అంటే లాగ్రాంజ్ పాయింట్-1 — ఇక్కడ సూర్యుడి భారీ గురుత్వాకర్షణ, భూమి గురుత్వాకర్షణ రెండూ ఒకదానికొకటి సమతుల్యం అవుతాయి!",
                "ఫలితంగా ఒక చిన్న బంతిని సరిగ్గా బ్యాలెన్స్ చేసినట్లు, శాటిలైట్ ఎక్కడికీ కొట్టుకుపోకుండా అత్యల్ప ఇంధనంతో అక్కడే తిరుగుతుంది.",
                "ఇంకో వింత ఏమిటంటే, సూర్యుడి ఉపరితలం 6,000 డిగ్రీల వేడితో ఉంటే, దాని బయటి కరోనా పొర మాత్రం లక్షల డిగ్రీల వేడితో మండుతుంది!",
                "ఈ ఉష్ణోగ్రత వింత ఎందుకు జరుగుతుందో, భూమిపై మొబైల్ నెట్‌వర్క్‌లను దెబ్బతీసే సౌర తుఫానులు ఎలా పుడతాయో ఆదిత్య-L1 గమనిస్తోంది.",
                "సౌర తుఫాను భూమిని తాకే 45 నిమిషాల ముందే మనకు హెచ్చరిక పంపే అంతరిక్ష వాతావరణ రక్షకుడిగా పనిచేస్తోంది!"
            ],
            "tags": ["aditya l1", "lagrange point science", "isro sun mission", "telugu space"],
            "description": "సూర్యుడు – భూమి మధ్య ఆదిత్య-L1 శాటిలైట్ కదలకుండా ఉండే L1 పాయింట్ ఫిజిక్స్ తెలుసుకోండి!",
        },
        "scene_cards": [
            {"tag": "STEP 1 // 1.5M KM JOURNEY", "headline_te": "భూమికి 15 లక్షల కి.మీ దూరంలో పరీక్ష", "sub_en": "1% OF SUN-EARTH DISTANCE", "split": False, "callout": "1.5M KM"},
            {"tag": "STEP 2 // GRAVITY BALANCE", "headline_te": "సూర్యుడు – భూమి గ్రావిటీ సమతుల్య స్థానం", "sub_en": "LAGRANGE POINT L1 HALO ORBIT", "split": True, "callout": "L1 PARKING"},
            {"tag": "STEP 3 // CORONA MYSTERY", "headline_te": "బయటి పొర ఎందుకు లక్ష రెట్లు వేడిగా ఉంది?", "sub_en": "SOLAR FLARE & CME MONITOR", "split": False, "callout": "1M+ KELVIN"},
            {"tag": "STEP 4 // EARTH SHIELD", "headline_te": "సౌర తుఫానుపై ముందస్తు హెచ్చరిక", "sub_en": "ISRO SPACE WEATHER GUARDIAN", "split": True, "callout": "45 MIN WARN"},
        ],
    },
]


def get_documentary_story(category: str, lang: str = "te", recent_titles: set[str] | None = None) -> dict | None:
    """
    Pick an unpublished real-place Documentary Story (temples, bridges, ancient science, history)
    with GPS metadata and scene-card details.
    """
    from content.dedup import clean_title, is_topic_duplicate
    from content.trends import fetch_topic_visuals, CURATED_TREND_VISUALS

    recent_titles = recent_titles or set()
    norm = category.lower()
    if "devotional" in norm:
        target = "trending_devotional"
    elif "history" in norm:
        target = "history"
    elif "news" in norm or "tech" in norm:
        target = "trending_news"
    else:
        target = "trending_facts"

    matches = [
        st for st in DOCUMENTARY_STORIES
        if st["category"] == target and lang in st and not is_topic_duplicate(clean_title(st[lang]["title"]), recent_titles)
    ]
    if not matches:
        matches = [
            st for st in DOCUMENTARY_STORIES
            if lang in st and not is_topic_duplicate(clean_title(st[lang]["title"]), recent_titles)
        ]

    if not matches:
        return None

    selected = matches[0]
    ld = selected[lang]
    title = clean_title(ld["title"])
    hook = ld["hook"]
    raw_lines = list(ld["lines"])
    spoken_lines = [hook] + raw_lines if (hook and hook[:16] not in raw_lines[0]) else raw_lines

    visual_urls = list(selected.get("verified_urls") or [])
    if len(visual_urls) < 6:
        fetched = fetch_topic_visuals(
            query=selected.get("search_query"),
            slug=selected.get("wiki_slug"),
            limit=10,
        )
        for u in fetched:
            if u not in visual_urls:
                visual_urls.append(u)
    if len(visual_urls) < 4:
        if "devotional" in target:
            fallback_list = CURATED_TREND_VISUALS.get("temple_mystery", [])
        elif "history" in target:
            fallback_list = CURATED_TREND_VISUALS.get("ancient_history", [])
        else:
            fallback_list = [
                "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1080&h=1080&fit=crop",
                "https://images.unsplash.com/photo-1518770660439-4636190af475?w=1080&h=1080&fit=crop",
                "https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?w=1080&h=1080&fit=crop",
                "https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=1080&h=1080&fit=crop",
            ]
        for u in fallback_list:
            if u not in visual_urls:
                visual_urls.append(u)

    return {
        "id": selected["id"],
        "category": selected["category"],
        "title": title,
        "hook": hook,
        "script_lines": raw_lines,
        "full_script": " ".join(spoken_lines),
        "tags": list(ld.get("tags", [])),
        "description": ld.get("description", ""),
        "rate": "+8%",
        "visual_mode": "documentary_hud",
        "gps": selected.get("gps", ""),
        "location_en": selected.get("location_en", ""),
        "scene_cards": selected.get("scene_cards", []),
        "subtitle_mode": selected.get("subtitle_mode", "kinetic_safe"),
        "bgm_mood": selected.get("bgm_mood", "heroic_tension"),
        "visual_urls": visual_urls,
        "source": "documentary_vault",
    }
