"""
character_stories.py - Rich Zero-API Character Storytelling Vault & Procedural Story Director

Supplies Flashman superhero physics/life stories, AI-human moral/tech thrillers,
and animated historical dramas in natural Telugu, complete with per-scene 2.5D
HTML5 Canvas storyboard metadata (camera moves, character rigs, poses, props, SFX).
"""

from datetime import datetime, timezone
import hashlib


# Scene blueprint helper so every story carries 8-10 synchronized 2.5D beats
def _scene(
    backdrop: str,
    character: str,
    pose: str,
    expression: str,
    prop: str = "",
    camera: str = "orbit_drift",
    transition: str = "whip",
    accent: str = "#FFD43B",
    sfx: str = "whoosh",
    label: str = "",
) -> dict:
    return {
        "backdrop": backdrop,
        "character": character,
        "pose": pose,
        "expression": expression,
        "prop": prop,
        "camera": camera,
        "transition": transition,
        "accent": accent,
        "sfx": sfx,
        "label": label,
    }


CHARACTER_STORIES = [
    # ═══════════════════════════════════════════════════════════════
    # SERIES 1: FLASHMAN (మెరుపు వీరుడు ఫ్లాష్‌మ్యాన్ — Superhero Science & Action)
    # ═══════════════════════════════════════════════════════════════
    {
        "id": "flashman_ep1_millisecond_bullet",
        "category": "trending_facts",
        "visual_style": "flashman_hero",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "heroic_tension",
        "te": {
            "hook": "ఒక్క మిల్లీసెకన్ ఆలస్యం జరిగితే ప్రాణం పోయేది!",
            "title": "ఫ్లాష్‌మ్యాన్ కాలంలో సమయాన్ని ఎలా ఆపాడు? కాంతి వేగపు భయంకర నిజం!",
            "lines": [
                "వేగంగా వస్తున్న తూటా గుండెకు సరిగ్గా అంగుళం దూరంలో ఆగిపోతే ఎలా ఉంటుంది?",
                "ఫ్లాష్‌మ్యాన్ తన శక్తిని పెంచిన క్షణంలో, అతని చుట్టూ ఉన్న ప్రపంచం మొత్తం స్తంభించిపోయింది.",
                "గాలిలో పడే వర్షపు చుక్కలు అద్దం ముక్కల్లా ఆకాశంలో అలాగే నిలిచిపోయాయి.",
                "ఐన్‌స్టీన్ సాపేక్ష సిద్ధాంతం ప్రకారం, మనం కాంతి వేగానికి దగ్గరగా వెళ్లే కొద్దీ కాలం నెమ్మదిస్తుంది.",
                "అంటే బయటి ప్రపంచానికి పది నిమిషాలు గడిస్తే, వేగంగా కదిలే వ్యక్తికి అది కేవలం ఒక్క సెకను మాత్రమే!",
                "తలతిరిగే ఈ వేగంలోనే ఫ్లాష్‌మ్యాన్ తూటా దిశను ఒక్క వేలితో పక్కకు తప్పించాడు.",
                "కానీ గుర్తుంచుకోండి... ప్రకృతి నియమం ప్రకారం వేగానికి అంతం లేదు, కాంతిని మించితే ఏం జరుగుతుందో..."
            ],
            "tags": ["telugu stories", "flashman", "time dilation", "physics telugu", "superhero story"],
            "description": "ఫ్లాష్‌మ్యాన్ కాంతి వేగంతో సమయాన్ని ఆపినప్పుడు సైన్స్ ఏం చెబుతుందో తెలుసుకోండి!",
        },
        "scenes": [
            _scene("storm_city", "flashman", "shocked", "shocked", "lightning_orb", "impact_shake", "flash_cut", "#FFD43B", "boom", "1ms!"),
            _scene("storm_city", "flashman", "running", "determined", "hourglass", "z_zoom_in", "zoom_through", "#FFD43B", "zap", ""),
            _scene("clockwork_void", "flashman", "floating", "awe", "clock_gears", "orbit_drift", "whip", "#00E5FF", "whoosh", "TIME FREEZE"),
            _scene("neon_lab", "scientist", "explaining", "focused", "hologram_screen", "whip_pan_left", "iris_wipe", "#00E5FF", "whoosh", "E=mc²"),
            _scene("clockwork_void", "flashman", "dodging", "focused", "clock_gears", "z_zoom_in", "zoom_through", "#FFD43B", "zap", ""),
            _scene("storm_city", "flashman", "pointing", "determined", "lightning_orb", "whip_pan_right", "flash_cut", "#FF6B35", "boom", "SAVE!"),
            _scene("deep_space", "flashman", "flying", "awe", "galaxy_spiral", "tilt_reveal", "zoom_through", "#A78BFA", "chime", "LIGHT SPEED?"),
            _scene("storm_city", "flashman", "hero_landing", "determined", "lightning_orb", "orbit_drift", "whip", "#FFD43B", "whoosh", ""),
        ],
    },
    {
        "id": "flashman_ep2_falling_train_momentum",
        "category": "trending_facts",
        "visual_style": "flashman_hero",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "heroic_tension",
        "te": {
            "hook": "వంద టన్నుల రైలును ఒక్క చేత్తో ఆపితే ఏమవుతుంది?",
            "title": "ఫ్లాష్‌మ్యాన్ చేసిన ఒక్క తప్పు! వేగం కంటే ప్రమాదకరమైన శక్తి ఏది?",
            "lines": [
                "విరిగిన వంతెనపై గంటకు రెండు వందల కిలోమీటర్ల వేగంతో దూసుకొస్తున్న రైలు!",
                "ప్రజలను కాపాడటానికి ఫ్లాష్‌మ్యాన్ ఒక్కసారిగా రైలుకు అడ్డుగా నిలబడి ఆపడానికి ప్రయత్నించాడు.",
                "కానీ భౌతిక శాస్త్రం ప్రకారం, ఒక్కసారిగా ఆపితే ఆ రైలు లోపలి ప్రయాణికులు గోడలకు విసిరివేయబడతారు!",
                "ఎందుకంటే వస్తువు వేగంతో పాటు భారీ ద్రవ్యరాశి కలిస్తే పుట్టే మొమెంటమ్ ఒక పర్వతమంత బలంగా ఉంటుంది.",
                "వెంటనే ఆలోచన మార్చుకున్న ఫ్లాష్‌మ్యాన్, రైలుకు ఎదురుగా కాకుండా పట్టాలపై వెనకనుంచి సమాంతరంగా పరుగెత్తాడు.",
                "నెమ్మదిగా ఘర్షణ శక్తిని పెంచుతూ, ఐదు సెకన్లలో రైలు వేగాన్ని సురక్షితంగా సున్నాకు తెచ్చాడు.",
                "బలం కంటే ఆలోచనతో కూడిన సైన్స్ ఎప్పుడూ ప్రాణాలను కాపాడుతుంది... ఇదే అసలు హీరోయిజం!"
            ],
            "tags": ["flashman telugu", "physics story", "superhero science", "telugu animation"],
            "description": "ఫ్లాష్‌మ్యాన్ విరిగిన వంతెనపై రైలును మొమెంటమ్ సైన్స్‌తో ఎలా కాపాడాడో చూడండి!",
        },
        "scenes": [
            _scene("sunset_horizon", "flashman", "shocked", "worried", "train", "impact_shake", "flash_cut", "#FF4D4D", "boom", "DANGER!"),
            _scene("storm_city", "flashman", "running", "determined", "lightning_orb", "whip_pan_right", "whip", "#FFD43B", "zap", ""),
            _scene("storm_city", "flashman", "dodging", "shocked", "shield", "z_zoom_in", "zoom_through", "#FF6B35", "boom", "MOMENTUM"),
            _scene("neon_lab", "scientist", "explaining", "focused", "hologram_screen", "orbit_drift", "iris_wipe", "#00E5FF", "whoosh", "P = m × v"),
            _scene("sunset_horizon", "flashman", "running", "focused", "train", "whip_pan_left", "whip", "#FFD43B", "zap", ""),
            _scene("sunset_horizon", "flashman", "hero_landing", "determined", "shield", "z_zoom_in", "flash_cut", "#22C55E", "boom", "SAFE!"),
            _scene("storm_city", "flashman", "triumph", "happy", "lightning_orb", "tilt_reveal", "whip", "#FFD43B", "chime", "BRAIN > POWER"),
            _scene("sunset_horizon", "hero_human", "triumph", "happy", "", "orbit_drift", "iris_wipe", "#38BDF8", "whoosh", ""),
        ],
    },
    {
        "id": "flashman_ep3_friction_invisible_wall",
        "category": "trending_news",
        "visual_style": "flashman_hero",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "heroic_tension",
        "te": {
            "hook": "భూమిపై ఘర్షణ శక్తి ఒక్క సెకను మాయమైతే ఏం జరుగుతుంది?",
            "title": "ఫ్లాష్‌మ్యాన్ విలన్ వేసిన వింత ట్రాప్: ఘర్షణ లేని నగరం!",
            "lines": [
                "నగరంలోని ప్రతి రోడ్డు అద్దంలా మారి, కార్లు అదుపు తప్పి గాల్లోకి జారిపోవడం మొదలైంది!",
                "ప్రతి వస్తువు మధ్య ఉండే ఘర్షణ శక్తిని ఒక విలన్ పరికరం పూర్తిగా సున్నా చేసేసింది.",
                "కాలు పెడితే నిలబడలేరు, గోడల్లోని మేకులు కూడా జారి కిందపడిపోయే విపత్తు!",
                "పరుగెత్తడానికి కాళ్లకు భూమి పట్టు దొరక్క ఫ్లాష్‌మ్యాన్ కూడా గాల్లోనే జారిపోయాడు.",
                "అప్పుడే అతను తన పాదాల వద్ద అధిక విద్యుత్ అయస్కాంత తరంగాలను సృష్టించి మెటల్ టవర్‌ను పట్టుకున్నాడు.",
                "గాలి నిరోధకతను మాత్రమే ఉపయోగించి, విలన్ యంత్రం వద్దకు దూసుకెళ్లి స్విచ్ ఆపేశాడు.",
                "మన కంటికి కనిపించని ఆ చిన్న ఘర్షణ లేకపోతే ఈ ప్రపంచం ఒక్క క్షణం కూడా నిలబడదు!"
            ],
            "tags": ["friction story", "flashman series", "telugu science stories", "ai character video"],
            "description": "ఘర్షణ శక్తి సున్నా అయితే నగరం ఎలా మారిందో ఫ్లాష్‌మ్యాన్ కథలో చూడండి!",
        },
        "scenes": [
            _scene("storm_city", "hero_human", "shocked", "worried", "shield", "impact_shake", "flash_cut", "#00E5FF", "boom", "ZERO FRICTION"),
            _scene("neon_lab", "ai_entity", "pointing", "determined", "microchip", "z_zoom_in", "whip", "#EF4444", "zap", "TRAP!"),
            _scene("storm_city", "flashman", "dodging", "worried", "lightning_orb", "whip_pan_left", "whip", "#FFD43B", "whoosh", ""),
            _scene("neon_lab", "scientist", "explaining", "focused", "hologram_screen", "orbit_drift", "page_flip", "#00E5FF", "whoosh", "NO GRIP!"),
            _scene("storm_city", "flashman", "flying", "determined", "lightning_orb", "z_zoom_in", "zoom_through", "#FFD43B", "zap", "MAGNETIC!"),
            _scene("neon_lab", "flashman", "hero_landing", "determined", "microchip", "impact_shake", "flash_cut", "#22C55E", "boom", "SHUTDOWN!"),
            _scene("sunset_horizon", "flashman", "triumph", "happy", "shield", "tilt_reveal", "iris_wipe", "#FFD43B", "chime", "PHYSICS WINS"),
            _scene("storm_city", "hero_human", "explaining", "awe", "", "orbit_drift", "whip", "#38BDF8", "whoosh", ""),
        ],
    },
    {
        "id": "flashman_ep4_blackout_capacitor",
        "category": "trending_news",
        "visual_style": "flashman_hero",
        "subtitle_mode": "hook_only",
        "bgm_mood": "heroic_tension",
        "te": {
            "hook": "నగరమంతా చీకటి, ఆసుపత్రుల్లో కరెంటు ఆగిపోయింది!",
            "title": "ఆసుపత్రి ప్రాణాలు కాపాడటానికి ఫ్లాష్‌మ్యాన్ తన శక్తినే బ్యాటరీగా మార్చిన క్షణం!",
            "lines": [
                "భారీ సౌర తుఫాను వల్ల రాష్ట్రమంతా విద్యుత్ గ్రిడ్ ఒక్కసారిగా పేలిపోయింది.",
                "ప్రధాన ఆసుపత్రిలో ఆక్సిజన్ యంత్రాలు ఆగిపోవడానికి కేవలం అరవై సెకన్ల సమయమే మిగిలింది.",
                "ఫ్లాష్‌మ్యాన్ తన పరుగు ద్వారా పుట్టే అపారమైన స్టాటిక్ విద్యుత్తును గ్రహించే దారిని గుర్తించాడు.",
                "నగర చుట్టూ మెరుపు వేగంతో వృత్తాకారంలో తిరుగుతూ, హై-వోల్టేజ్ కాయిల్స్‌లోకి శక్తిని పంపించాడు.",
                "ప్రతి మలుపుతో వేగం పెరిగి, అతని శరీరం చుట్టూ నీలిరంగు మెరుపు కవచం ఏర్పడింది.",
                "అరవైవ సెకనులో ఆసుపత్రి జనరేటర్లు మళ్లీ వెలుగులు విరజిమ్మాయి — వందలాది ప్రాణాలు నిలిచాయి.",
                "వేగం వినాశనానికి కాదు, సరైన దిశలో పెడితే అది మహాశక్తిగా మారుతుందని ఆ రాత్రి నిరూపించింది!"
            ],
            "tags": ["flashman", "solar storm story", "telugu inspirational story", "superhero"],
            "description": "సౌర తుఫాను బ్లాకౌట్‌లో ఫ్లాష్‌మ్యాన్ స్టాటిక్ విద్యుత్‌తో ప్రాణాలను కాపాడిన అద్భుత కథ!",
        },
        "scenes": [
            _scene("deep_space", "ai_entity", "shocked", "worried", "galaxy_spiral", "impact_shake", "flash_cut", "#FF6B35", "boom", "BLACKOUT"),
            _scene("storm_city", "hero_human", "worried", "worried", "hologram_screen", "whip_pan_left", "whip", "#EF4444", "whoosh", "60 SECONDS"),
            _scene("storm_city", "flashman", "thinking", "focused", "lightning_orb", "z_zoom_in", "zoom_through", "#FFD43B", "zap", ""),
            _scene("neon_lab", "flashman", "running", "determined", "lightning_orb", "orbit_drift", "whip", "#00E5FF", "zap", "STATIC CHARGE"),
            _scene("storm_city", "flashman", "flying", "determined", "shield", "z_zoom_in", "zoom_through", "#00E5FF", "zap", "MAX VOLTAGE"),
            _scene("neon_lab", "hero_human", "triumph", "happy", "hologram_screen", "tilt_reveal", "flash_cut", "#22C55E", "chime", "POWER ON!"),
            _scene("storm_city", "flashman", "hero_landing", "happy", "lightning_orb", "orbit_drift", "iris_wipe", "#FFD43B", "whoosh", ""),
            _scene("sunset_horizon", "flashman", "pointing", "determined", "", "tilt_reveal", "whip", "#FFD43B", "chime", "LIGHT SAVED"),
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    # SERIES 2: AI HUMAN & MORAL DRAMAS (AI మానవ కథలు)
    # ═══════════════════════════════════════════════════════════════
    {
        "id": "ai_human_mirror_memory",
        "category": "trending_news",
        "visual_style": "ai_human_drama",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "mystery_pulse",
        "te": {
            "hook": "మనిషి తన జ్ఞాపకాలను ఏఐకి అమ్మేస్తే ఏం జరుగుతుంది?",
            "title": "2040లో అమ్ముడైన చివరి జ్ఞాపకం: ఏఐ మానవుడి భావోద్వేగ కథ!",
            "lines": [
                "రవి పేదరికంతో పోరాడుతూ, తన చిన్ననాటి అత్యంత సంతోషకరమైన జ్ఞాపకాన్ని డిజిటల్ మార్కెట్‌లో అమ్మేశాడు.",
                "ఒక బటన్ నొక్కగానే ఆ జ్ఞాపకం అతని మెదడు నుంచి మెరుపులా ఏఐ క్లౌడ్‌లోకి వెళ్లిపోయింది.",
                "చేతిలో డబ్బు వచ్చింది కానీ, అమ్మ నవ్వు ఎలా ఉంటుందో అతనికి గుర్తుకు రావడం ఆగిపోయింది.",
                "ప్రతిరోజూ అద్దం ముందు నిలబడి తన గతాన్ని గుర్తుచేసుకోవడానికి ప్రయత్నించేవాడు.",
                "ఆరు నెలల తర్వాత, ఒక హ్యూమనాయిడ్ రోబో అతని ఇంటి తలుపు తట్టి ఆ జ్ఞాపకాన్ని వెనక్కి ఇచ్చింది.",
                "ఆ రోబో అన్న ఒక్క మాట అతన్ని కదిలించింది — డబ్బుతో అన్నింటినీ కొనొచ్చు కానీ మనిషి మనసుని కాదు!",
                "టెక్నాలజీ మన జీవితాన్ని సులభతరం చేయాలి తప్ప, మన ఆత్మను కాజేయకూడదు... నిజమే కదా?"
            ],
            "tags": ["ai human story", "emotional telugu story", "future tech story", "moral story"],
            "description": "భవిష్యత్తులో జ్ఞాపకాలను అమ్మేస్తే జరిగే భావోద్వేగ పరిణామాన్ని ఈ AI మానవ కథలో చూడండి.",
        },
        "scenes": [
            _scene("neon_lab", "hero_human", "worried", "worried", "microchip", "z_zoom_in", "whip", "#00E5FF", "whoosh", "2040 AD"),
            _scene("neon_lab", "ai_entity", "pointing", "focused", "hologram_screen", "whip_pan_right", "zoom_through", "#A78BFA", "zap", "UPLOAD MEMORY"),
            _scene("sunset_horizon", "hero_human", "thinking", "worried", "hourglass", "orbit_drift", "iris_wipe", "#94A3B8", "whoosh", "FORGOTTEN"),
            _scene("forest_night", "hero_human", "shocked", "worried", "hourglass", "impact_shake", "whip", "#60A5FA", "boom", ""),
            _scene("neon_lab", "ai_entity", "explaining", "awe", "microchip", "whip_pan_left", "flash_cut", "#22C55E", "chime", "RETURNED"),
            _scene("sunset_horizon", "hero_human", "triumph", "happy", "shield", "tilt_reveal", "iris_wipe", "#FFD43B", "chime", "HUMAN HEART"),
            _scene("neon_lab", "ai_entity", "thinking", "awe", "hologram_screen", "orbit_drift", "whip", "#00E5FF", "whoosh", ""),
        ],
    },
    {
        "id": "ai_human_perfect_clone_trap",
        "category": "trending_news",
        "visual_style": "ai_human_drama",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "mystery_pulse",
        "te": {
            "hook": "మీ గొంతుతో మీ కుటుంబంతో మాట్లాడే అజ్ఞాత వ్యక్తి ఎవరు?",
            "title": "డీప్‌ఫేక్ క్లోన్ చేసిన రహస్య ఫోన్ కాల్: 30 సెకన్ల సైబర్ ఉచ్చు!",
            "lines": [
                "అర్ధరాత్రి సరిగ్గా రెండు గంటలకు అరుణ్ భార్యకు తన భర్త నంబర్ నుంచే వీడియో కాల్ వచ్చింది.",
                "స్క్రీన్ మీద అరుణ్ భయపడుతూ, వెంటనే యాభై వేలు పంపమని కన్నీళ్లతో అడుగుతున్నాడు.",
                "గొంతు, ముఖ కవళికలు, మాట్లాడే విధానం అంతా వంద శాతం అరుణ్‌లాగే ఉన్నాయి.",
                "కానీ ఆమె డబ్బు పంపే ముందు, ఒక్క సెకను ఆలోచించి తన భర్తకు మాత్రమే తెలిసిన ఒక చిన్న ప్రశ్న అడిగింది.",
                "ఆ స్క్రీన్ మీద ఉన్న డిజిటల్ క్లోన్ తడబడి, ఒక్కసారిగా కాల్ కట్ చేసేసింది!",
                "ఏఐ వాయిస్ క్లోనింగ్ కాలంలో, కేవలం మూడు సెకన్ల ఆడియోతో ఎవరి గొంతునైనా నకిలీ చేయవచ్చు.",
                "అందుకే అత్యవసర కాల్స్ వచ్చినప్పుడు కుటుంబంతో ఒక రహస్య కోడ్ పదం పెట్టుకోవడం ప్రాణరక్షకం!"
            ],
            "tags": ["deepfake warning", "ai awareness telugu", "cyber safety story", "ai human"],
            "description": "డీప్‌ఫేక్ ఏఐ ఉచ్చు నుంచి ఒక్క ప్రశ్నతో ఎలా తప్పించుకున్నారో ఈ కథలో చూడండి.",
        },
        "scenes": [
            _scene("forest_night", "hero_human", "shocked", "worried", "hologram_screen", "impact_shake", "flash_cut", "#EF4444", "boom", "02:00 AM"),
            _scene("neon_lab", "ai_entity", "explaining", "focused", "microchip", "z_zoom_in", "zoom_through", "#A78BFA", "zap", "VOICE CLONE"),
            _scene("neon_lab", "hero_human", "thinking", "focused", "shield", "whip_pan_left", "whip", "#00E5FF", "whoosh", "WAIT..."),
            _scene("courtroom", "detective", "pointing", "determined", "hologram_screen", "z_zoom_in", "flash_cut", "#FFD43B", "zap", "CODE WORD!"),
            _scene("neon_lab", "ai_entity", "dodging", "shocked", "microchip", "impact_shake", "whip", "#EF4444", "boom", "FAILED!"),
            _scene("sunset_horizon", "hero_human", "triumph", "happy", "shield", "tilt_reveal", "iris_wipe", "#22C55E", "chime", "STAY SMART"),
            _scene("neon_lab", "detective", "explaining", "determined", "microchip", "orbit_drift", "whip", "#38BDF8", "whoosh", ""),
        ],
    },
    {
        "id": "ai_human_doctor_vs_machine",
        "category": "trending_facts",
        "visual_style": "ai_human_drama",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "heroic_tension",
        "te": {
            "hook": "రోబో డాక్టర్ కనుగొనలేని వ్యాధిని మనిషి ఎలా పట్టుకున్నాడు?",
            "title": "మెషీన్ విశ్లేషణ vs మనిషి అనుభవం: ఆపరేషన్ థియేటర్‌లో జరిగిన అద్భుతం!",
            "lines": [
                "అత్యాధునిక మెడికల్ ఏఐ ఒక రోగి రిపోర్టులను స్కాన్ చేసి, చికిత్స అసాధ్యమని తేల్చేసింది.",
                "కానీ ముప్పై ఏళ్ల అనుభవం ఉన్న వృద్ధ డాక్టర్ ఆ రిపోర్టులను కాకుండా రోగి కళ్లలోకి చూశాడు.",
                "రోగి చేతి వేళ్లలో ఉన్న చిన్న వణుకు, మాటలోని భయాన్ని ఆ డాక్టర్ క్షణాల్లో గుర్తించాడు.",
                "ఏఐ కేవలం డేటాలోని అంకెలను మాత్రమే చదివింది — కానీ ఆ అంకెల వెనుక ఉన్న అలవాటును చూడలేకపోయింది.",
                "అరుదైన లోహ విషప్రభావాన్ని గుర్తించి, సరైన మందు ఇచ్చిన రెండు రోజుల్లోనే రోగి కోలుకున్నాడు.",
                "డేటా ఎంత పెరిగినా, మనిషి హృదయం చేసే సూక్ష్మ పరిశీలనకు ప్రత్యామ్నాయం ఎప్పటికీ ఉండదు.",
                "అందుకే రాబోయే కాలంలో ఏఐ మరియు మానవ మేధస్సు కలిస్తేనే అద్భుతాలు పుడతాయి!"
            ],
            "tags": ["doctor vs ai", "human intelligence", "telugu inspiring story", "ai story"],
            "description": "రోబో డాక్టర్ చేతులెత్తేసిన కేసును మనిషి అనుభవం ఎలా గెలిచిందో చూడండి.",
        },
        "scenes": [
            _scene("neon_lab", "ai_entity", "explaining", "focused", "hologram_screen", "z_zoom_in", "iris_wipe", "#00E5FF", "whoosh", "99% SCAN"),
            _scene("neon_lab", "hero_human", "worried", "worried", "hourglass", "whip_pan_left", "whip", "#EF4444", "boom", "CRITICAL"),
            _scene("courtroom", "scientist", "thinking", "focused", "clock_gears", "orbit_drift", "page_flip", "#FFD43B", "whoosh", "CLUE FOUND"),
            _scene("neon_lab", "scientist", "pointing", "determined", "microchip", "z_zoom_in", "zoom_through", "#22C55E", "zap", "REAL CAUSE!"),
            _scene("sunset_horizon", "hero_human", "triumph", "happy", "shield", "tilt_reveal", "flash_cut", "#22C55E", "chime", "SAVED!"),
            _scene("neon_lab", "ai_entity", "awe" if False else "thinking", "awe", "hologram_screen", "orbit_drift", "whip", "#38BDF8", "chime", "AI + HUMAN"),
            _scene("sunset_horizon", "scientist", "explaining", "happy", "", "tilt_reveal", "iris_wipe", "#FFD43B", "whoosh", ""),
        ],
    },
    {
        "id": "ai_human_last_lighthouse",
        "category": "trending_facts",
        "visual_style": "ai_human_drama",
        "subtitle_mode": "hook_only",
        "bgm_mood": "mystery_pulse",
        "te": {
            "hook": "సముద్రపు తుఫానులో దారి తప్పిన ఓడను కాపాడిన అదృశ్య దీపం!",
            "title": "ఆఖరి లైట్‌హౌస్ కాపలాదారు: సాంకేతికత ఆగిన చోట మొదలైన కథ!",
            "lines": [
                "అట్లాంటిక్ మహాసముద్రంలో భయంకర తుఫాను వల్ల ఓడలోని జీపీఎస్ మరియు శాటిలైట్ సిగ్నల్స్ పూర్తిగా ఆగిపోయాయి.",
                "సహాయం కోరే మార్గం లేక వందలాది ప్రయాణికులు పదునైన రాళ్ల వైపు కొట్టుకుపోతున్నారు.",
                "అదే సమయంలో వందేళ్ల నాటి పాత లైట్‌హౌస్ టవర్ పైభాగంలో ఒక వెలుగు మళ్లీ వెలిగింది.",
                "ఆధునిక కంప్యూటర్లు పనిచేయని వేళ, ముసలి కాపలాదారు చేతితో తిప్పే భారీ అద్దపు దీపం దారి చూపింది.",
                "ఆ ఒక్క కాంతి కిరణాన్ని పట్టుకుని కెప్టెన్ ఓడను ప్రమాదకరమైన బండరాళ్ల నుంచి తప్పించాడు.",
                "మనం ఎంత ఆధునిక యుగంలోకి వెళ్లినా, ప్రాథమిక జ్ఞానం ఎప్పటికీ మనకు ప్రాణవాయువులాంటిది.",
                "ఎందుకంటే సాంకేతికత ఆగిన క్షణంలో మనిషి ధైర్యమే దారి చూపుతుంది!"
            ],
            "tags": ["lighthouse story", "telugu moral drama", "storm rescue", "storytelling telugu"],
            "description": "జీపీఎస్ ఆగిపోయిన తుఫానులో పాత దీపం వందలాది ప్రాణాలను ఎలా కాపాడిందో చూడండి.",
        },
        "scenes": [
            _scene("ocean_abyss", "hero_human", "shocked", "worried", "hologram_screen", "impact_shake", "flash_cut", "#38BDF8", "boom", "GPS LOST!"),
            _scene("ocean_abyss", "detective", "worried", "worried", "hourglass", "whip_pan_left", "whip", "#EF4444", "whoosh", "STORM"),
            _scene("forest_night", "sage", "thinking", "determined", "temple_diya", "z_zoom_in", "zoom_through", "#FFD43B", "zap", "OLD BEACON"),
            _scene("sunset_horizon", "sage", "pointing", "determined", "temple_diya", "tilt_reveal", "flash_cut", "#FFD43B", "chime", "LIGHT ON!"),
            _scene("ocean_abyss", "hero_human", "triumph", "happy", "shield", "whip_pan_right", "iris_wipe", "#22C55E", "whoosh", "SAFE HARBOR"),
            _scene("sunset_horizon", "sage", "explaining", "awe", "temple_diya", "orbit_drift", "whip", "#FFD43B", "chime", "WISDOM"),
            _scene("ocean_abyss", "hero_human", "triumph", "happy", "", "tilt_reveal", "iris_wipe", "#38BDF8", "whoosh", ""),
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    # SERIES 3: ANIMATED HISTORICAL & STRATEGY HEROES
    # ═══════════════════════════════════════════════════════════════
    {
        "id": "tenali_rama_invisible_painting",
        "category": "history",
        "visual_style": "historical_chronicle",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "heroic_tension",
        "te": {
            "hook": "తెలివిలేని వారికి మాత్రమే కనిపించని రహస్య చిత్రం!",
            "title": "తెనాలి రామకృష్ణుడి ఖాళీ కాన్వాస్: రాజాస్థానాన్ని వణికించిన తెలివి!",
            "lines": [
                "విజయనగర ఆస్థానానికి వచ్చిన ఒక మోసగాడు, తాను గీసిన చిత్రం కేవలం మేధావులకు మాత్రమే కనిపిస్తుందని చెప్పాడు.",
                "బంగారు నాణేల సంచులు తీసుకుని, గోడపై ఖాళీ వస్త్రాన్ని కట్టి అందరినీ మూర్ఖులను చేశాడు.",
                "తాము తెలివితక్కువవారమని ఎక్కడ అంటారోనని మంత్రులంతా ఆ ఖాళీ వస్త్రాన్ని చూసి అద్భుతం అని పొగిడారు.",
                "అప్పుడే అడుగుపెట్టిన తెనాలి రామకృష్ణుడు ఆ వస్త్రం వైపు చూసి ఒక్క క్షణం గట్టిగా నవ్వాడు.",
                "రాజా, మీ మంత్రి గారిలా నాకూ చిత్రం కనిపిస్తోంది — కానీ అందులోని అడవి సింహం ఇప్పుడు పారిపోతోందని అరిచాడు!",
                "మోసగాడు భయపడి, తన కుట్ర బయటపడిందని అంగీకరించి రాజు కాళ్లపై పడ్డాడు.",
                "ఇతరుల భయాన్ని ఆయుధంగా వాడుకునేవారిని ఆటపట్టించడానికి ఒక్క నిజమైన ధైర్యం చాలు!"
            ],
            "tags": ["tenali rama story", "telugu history animation", "clever story", "vijayanagara"],
            "description": "తెనాలి రామకృష్ణుడు ఖాళీ వస్త్రంతో మోసగాడిని ఎలా పట్టించాడో యానిమేటెడ్ కథలో చూడండి!",
        },
        "scenes": [
            _scene("ancient_fort", "detective", "explaining", "focused", "ancient_scroll", "z_zoom_in", "page_flip", "#FFD43B", "whoosh", "ROYAL COURT"),
            _scene("courtroom", "hero_human", "shocked", "awe", "ancient_scroll", "whip_pan_right", "whip", "#F59E0B", "boom", "EMPTY CANVAS?"),
            _scene("courtroom", "sage", "thinking", "happy", "shield", "z_zoom_in", "zoom_through", "#22C55E", "zap", "TENALI'S PLAN"),
            _scene("courtroom", "sage", "pointing", "happy", "ancient_scroll", "impact_shake", "flash_cut", "#FFD43B", "boom", "CAUGHT!"),
            _scene("ancient_fort", "detective", "dodging", "worried", "hourglass", "whip_pan_left", "whip", "#EF4444", "whoosh", "EXPOSED"),
            _scene("ancient_fort", "sage", "triumph", "happy", "ancient_scroll", "tilt_reveal", "iris_wipe", "#FFD43B", "chime", "PURE WIT!"),
            _scene("sunset_horizon", "sage", "explaining", "awe", "", "orbit_drift", "page_flip", "#F59E0B", "whoosh", ""),
        ],
    },
    {
        "id": "vikramaditya_bethala_decision",
        "category": "history",
        "visual_style": "historical_chronicle",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "mystery_pulse",
        "te": {
            "hook": "సమాధానం చెప్పకపోతే తల వెయ్యి ముక్కలవుతుంది!",
            "title": "విక్రమార్కుడు – బేతాళుడి చివరి పరీక్ష: నిజమైన రాజు ఎవరు?",
            "lines": [
                "అర్ధరాత్రి చీకటి అడవిలో నడుస్తున్న విక్రమార్కుడి భుజంపై ఉన్న బేతాళుడు ఒక చిక్కు ప్రశ్న వేశాడు.",
                "రెండు రాజ్యాలు యుద్ధంలో ఉన్నప్పుడు, ఒక సేనాధిపతి శత్రువుల దాడి నుంచి తన గ్రామాన్ని రక్షించడానికి రహదారిని కూల్చాడు.",
                "దానివల్ల గ్రామం బతికింది కానీ, ఆ దారిలో వస్తున్న రాజు సైన్యం ఆలస్యమై యుద్ధంలో ఓడిపోయింది.",
                "ఆ సేనాధిపతి దేశద్రోహా లేదా వీరుడా? తెలిసి కూడా సమాధానం చెప్పకపోతే నీ తల పగిలిపోతుంది అన్నాడు బేతాళుడు!",
                "విక్రమార్కుడు ఒక్క క్షణం ఆలోచించి, ప్రజల ప్రాణాల కంటే పెద్ద సింహాసనం ఈ భూమిపై లేదని తీర్పు చెప్పాడు.",
                "తన ప్రజలను కాపాడిన సేనాధిపతే అసలైన రాజు అని వినగానే బేతాళుడు నవ్వి ఆకాశంలోకి ఎగిరిపోయాడు.",
                "సరైన ధర్మం తెలుసుకోవడానికి చట్టం కంటే మానవత్వం ఎప్పుడూ ఒక అడుగు ముందుంటుంది!"
            ],
            "tags": ["vikramaditya bethala", "telugu moral story", "king wisdom", "animated story"],
            "description": "బేతాళుడు అడిగిన ధర్మ సంకట ప్రశ్నకు విక్రమార్కుడు చెప్పిన అద్భుత సమాధానం!",
        },
        "scenes": [
            _scene("forest_night", "warrior_queen", "running", "determined", "shield", "z_zoom_in", "whip", "#A78BFA", "boom", "MIDNIGHT TEST"),
            _scene("forest_night", "ai_entity", "floating", "shocked", "hourglass", "orbit_drift", "zoom_through", "#EF4444", "zap", "RIDDLE!"),
            _scene("ancient_fort", "hero_human", "dodging", "worried", "shield", "impact_shake", "flash_cut", "#FF6B35", "boom", "WAR CHOICE"),
            _scene("courtroom", "warrior_queen", "thinking", "focused", "ancient_scroll", "whip_pan_left", "page_flip", "#FFD43B", "whoosh", "DHARMA?"),
            _scene("forest_night", "warrior_queen", "explaining", "determined", "temple_diya", "z_zoom_in", "flash_cut", "#22C55E", "chime", "PEOPLE FIRST!"),
            _scene("deep_space", "ai_entity", "flying", "awe", "galaxy_spiral", "tilt_reveal", "iris_wipe", "#A78BFA", "chime", "TRUE KING"),
            _scene("forest_night", "warrior_queen", "hero_landing", "determined", "", "orbit_drift", "whip", "#FFD43B", "whoosh", ""),
        ],
    },
    {
        "id": "rudramadevi_night_strategy",
        "category": "history",
        "visual_style": "historical_chronicle",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "heroic_tension",
        "te": {
            "hook": "వేలాది శత్రు సైన్యాన్ని కేవలం దివిటీలతో ఎలా తరిమికొట్టారు?",
            "title": "రాణి రుద్రమదేవి అడవి మాయావ్యూహం: శత్రువుల గుండెల్లో వణుకు!",
            "lines": [
                "ఓరుగల్లు కోట బయట దేవగిరి శత్రు సైన్యం తమ సంఖ్యాబలంతో గర్జిస్తూ శిబిరాలు వేసింది.",
                "నేరుగా యుద్ధం చేస్తే తమ సైన్యానికి భారీ నష్టం జరుగుతుందని రాణి రుద్రమదేవి గ్రహించింది.",
                "ఆ రాత్రి ఆమె అడవిలోని వందలాది చెట్లకు, పొదలకు కాగడాలు కట్టించి నిశ్శబ్దంగా మంటలు పెట్టించింది.",
                "కొండల మీద డ్రమ్ములు వాయిస్తూ, నాలుగు వైపుల నుంచి లక్ష మంది సైన్యం వస్తున్న భ్రమను సృష్టించింది.",
                "చుట్టూ వెలుగుతున్న మంటలు చూసిన శత్రు సైన్యం తాము చుట్టుముట్టబడ్డామని భయపడి పరుగులు తీసింది.",
                "ఒక్క చుక్క రక్తం చిందించకుండానే బుద్ధి బలంతో మహా సైన్యాన్ని జయించింది మన తెలుగు వీరనారి.",
                "యుద్ధాల్లో గెలిచేది ఎప్పుడూ ఆయుధాలు కాదు — సరైన వ్యూహం మరియు అజేయమైన ధైర్యం!"
            ],
            "tags": ["rani rudramadevi", "kakatiya history", "war strategy", "telugu stories"],
            "description": "రాణి రుద్రమదేవి శత్రువులను కేవలం తెలివైన వ్యూహంతో ఎలా భయపెట్టిందో చూడండి!",
        },
        "scenes": [
            _scene("ancient_fort", "warrior_queen", "thinking", "determined", "ancient_scroll", "z_zoom_in", "page_flip", "#FF6B35", "boom", "WARUGALLU"),
            _scene("forest_night", "warrior_queen", "pointing", "determined", "temple_diya", "whip_pan_right", "whip", "#FFD43B", "zap", "NIGHT PLAN"),
            _scene("forest_night", "hero_human", "running", "focused", "temple_diya", "orbit_drift", "zoom_through", "#F59E0B", "whoosh", "1000 TORCHES"),
            _scene("ancient_fort", "detective", "shocked", "worried", "shield", "impact_shake", "flash_cut", "#EF4444", "boom", "SURROUNDED!"),
            _scene("ancient_fort", "warrior_queen", "hero_landing", "determined", "shield", "z_zoom_in", "flash_cut", "#FFD43B", "chime", "VICTORY!"),
            _scene("sunset_horizon", "warrior_queen", "triumph", "happy", "ancient_scroll", "tilt_reveal", "iris_wipe", "#FF6B35", "chime", "MIND OVER FORCE"),
            _scene("ancient_fort", "warrior_queen", "explaining", "awe", "", "orbit_drift", "page_flip", "#FFD43B", "whoosh", ""),
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    # SERIES 4: DEVOTIONAL WISDOM STORIES (భక్తి & ఆధ్యాత్మిక కథలు)
    # ═══════════════════════════════════════════════════════════════
    {
        "id": "krishna_arjuna_golden_arrow",
        "category": "trending_devotional",
        "visual_style": "historical_chronicle",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "devotional_warm",
        "te": {
            "hook": "అర్జునుడి రథం మహాభారత యుద్ధం తర్వాత ఎందుకు బూడిదైపోయింది?",
            "title": "కురుక్షేత్ర యుద్ధం చివర్లో శ్రీకృష్ణుడు బయటపెట్టిన భయంకర నిజం!",
            "lines": [
                "పద్దెనిమిది రోజుల కురుక్షేత్ర యుద్ధం ముగిసిన తర్వాత అర్జునుడు విజయోత్సాహంతో తన గాండీవాన్ని పక్కన పెట్టాడు.",
                "శ్రీకృష్ణుడు ఒక్కసారిగా నవ్వి, అర్జునా ముందు నీవు రథం దిగి దూరంగా వెళ్లు అని ఆజ్ఞాపించాడు.",
                "అర్జునుడు కిందకు దిగిన తర్వాత చివరగా శ్రీకృష్ణుడు తన పాదాన్ని రథం నుంచి బయటకు పెట్టాడు.",
                "అదే క్షణంలో ఆ రథం భయంకరమైన శబ్దంతో మంటల్లో కాలి క్షణాల్లో బూడిదైపోయింది!",
                "కంగారుపడ్డ అర్జునుడికి కృష్ణుడు చెప్పాడు — భీష్ముడు, ద్రోణుడు, కర్ణుడి దివ్యాస్త్రాల శక్తితో ఈ రథం ఎప్పుడో కాలిపోయింది.",
                "యుద్ధం ముగిసే వరకు కేవలం నా సంకల్పం మరియు హనుమంతుని పతాకం మాత్రమే దీనిని కాపాడాయి!",
                "మన విజయం వెనుక మన శ్రమతో పాటు దైవ రక్షణ కూడా ఉందని మర్చిపోకూడదు... ఇదే గీతా సారం!"
            ],
            "tags": ["krishna arjuna story", "mahabharata secrets", "telugu devotional story", "bhakti"],
            "description": "కురుక్షేత్ర యుద్ధం తర్వాత అర్జునుడి రథం ఎందుకు బూడిదైపోయిందో ఆ రహస్యం తెలుసుకోండి!",
        },
        "scenes": [
            _scene("sunset_horizon", "warrior_queen", "triumph", "happy", "shield", "z_zoom_in", "whip", "#F59E0B", "boom", "DAY 18 END"),
            _scene("golden_temple", "sage", "pointing", "focused", "temple_diya", "whip_pan_left", "iris_wipe", "#FFD43B", "whoosh", "STEP DOWN!"),
            _scene("sunset_horizon", "hero_human", "shocked", "worried", "hourglass", "orbit_drift", "whip", "#F59E0B", "whoosh", ""),
            _scene("storm_city", "sage", "explaining", "determined", "lightning_orb", "impact_shake", "flash_cut", "#EF4444", "boom", "ASHES!"),
            _scene("golden_temple", "sage", "floating", "awe", "temple_diya", "z_zoom_in", "zoom_through", "#FFD43B", "chime", "DIVINE GRACE"),
            _scene("golden_temple", "hero_human", "thinking", "awe", "ancient_scroll", "tilt_reveal", "page_flip", "#F59E0B", "chime", "HUMILITY"),
            _scene("sunset_horizon", "sage", "explaining", "happy", "temple_diya", "orbit_drift", "iris_wipe", "#FFD43B", "whoosh", ""),
        ],
    },
    {
        "id": "narada_bhakthi_farmer_story",
        "category": "trending_devotional",
        "visual_style": "historical_chronicle",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "devotional_warm",
        "te": {
            "hook": "రోజంతా జపం చేసే నారదుడి కంటే ఓ సాధారణ రైతు ఎలా గొప్పవాడయ్యాడు?",
            "title": "విష్ణువు చూపించిన నిజమైన భక్తుడు: నారద మహర్షి గర్వం తగ్గిన కథ!",
            "lines": [
                "రోజంతా తంబురా పట్టుకుని నారాయణ నామం జపించే తనే భూలోకంలో అతిపెద్ద భక్తుడనని నారదుడికి చిన్న గర్వం కలిగింది.",
                "అది గమనించిన మహావిష్ణువు నవ్వుతూ, ఒక పల్లెటూరి రైతు ఇంటిని చూపించి వెళ్ళమన్నాడు.",
                "ఆ రైతు ఉదయం నిద్రలేచినప్పుడు ఒక్కసారి నారాయణ అని పలికి, రోజంతా పొలంలో కష్టపడి పనిచేశాడు.",
                "రాత్రి పడుకునే ముందు మళ్లీ ఒక్కసారి దేవుడికి నమస్కరించి నిద్రపోయాడు — రోజంతా ఆ దేవుడి ఊసే లేదు!",
                "కోపంతో తిరిగివచ్చిన నారదుడికి విష్ణువు ఒక నూనె గిన్నె ఇచ్చి, చుక్క ఒలకకుండా లోకం చుట్టి రమ్మన్నాడు.",
                "నారదుడు ఆ గిన్నె పైనే దృష్టి పెట్టి తిరిగివచ్చి, ఒక్కసారి కూడా నామం తలవలేదని ఒప్పుకున్నాడు.",
                "కుటుంబ బాధ్యతలను మోస్తూ కూడా ఒక్క క్షణం నన్ను మర్చిపోని ఆ రైతు భక్తే మిన్న అని విష్ణువు చాటిచెప్పాడు!"
            ],
            "tags": ["narada story", "telugu devotional story", "vishnu story", "bhakti moral"],
            "description": "పని చేస్తూనే భక్తిని నిలబెట్టుకునే సాధారణ రైతు గొప్పతనాన్ని విష్ణువు ఎలా నిరూపించాడో చూడండి.",
        },
        "scenes": [
            _scene("golden_temple", "sage", "floating", "happy", "temple_diya", "orbit_drift", "iris_wipe", "#FFD43B", "chime", "NARADA"),
            _scene("sunset_horizon", "hero_human", "running", "focused", "hourglass", "whip_pan_left", "whip", "#22C55E", "whoosh", "HARD WORK"),
            _scene("golden_temple", "sage", "shocked", "worried", "temple_diya", "z_zoom_in", "whip", "#F59E0B", "boom", "ONLY TWICE?"),
            _scene("courtroom", "sage", "dodging", "focused", "clock_gears", "z_zoom_in", "zoom_through", "#FFD43B", "whoosh", "OIL BOWL TEST"),
            _scene("golden_temple", "sage", "thinking", "awe", "temple_diya", "impact_shake", "flash_cut", "#A78BFA", "chime", "REALIZED!"),
            _scene("sunset_horizon", "hero_human", "triumph", "happy", "temple_diya", "tilt_reveal", "iris_wipe", "#22C55E", "chime", "WORK IS WORSHIP"),
            _scene("golden_temple", "sage", "explaining", "awe", "", "orbit_drift", "page_flip", "#FFD43B", "whoosh", ""),
        ],
    },
    {
        "id": "shiva_parvati_ganesha_race",
        "category": "trending_devotional",
        "visual_style": "historical_chronicle",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "devotional_warm",
        "te": {
            "hook": "మయూరం మీద ఎగిరిన సుబ్రహ్మణ్యుడిని వినాయకుడు ఎలా ఓడించాడు?",
            "title": "జ్ఞాన ఫలం కోసం జరిగిన విశ్వ పరుగు: గణేశుడి బుద్ధి బలం!",
            "lines": [
                "కైలాసంలో దివ్యమైన జ్ఞాన ఫలం కోసం ముల్లోకాలను చుట్టి వచ్చే పోటీ మొదలైంది.",
                "సుబ్రహ్మణ్య స్వామి తన నెమలి వాహనంపై మెరుపు వేగంతో అంతరిక్షంలోకి ఎగిరిపోయాడు.",
                "కానీ తన బొజ్జతో, చిన్న మూషిక వాహనంతో అంత దూరం ప్రయాణించడం వినాయకుడికి కష్టమే!",
                "ఒక్క క్షణం ఆలోచించిన గణేశుడు, తల్లిదండ్రులైన శివపార్వతుల చుట్టూ నెమ్మదిగా మూడు ప్రదక్షిణలు చేశాడు.",
                "ప్రపంచం మొత్తం తల్లిదండ్రుల పాదాల వద్దే ఉందని శాస్త్రాల సారాన్ని ప్రశాంతంగా వివరించాడు.",
                "లోకమంతా తిరిగివచ్చిన సుబ్రహ్మణ్యుడు సైతం తమ్ముడి మేధస్సుకు తలదించాడు.",
                "వేగంగా పరుగెత్తడం కంటే, అసలు లక్ష్యాన్ని తెలివితో అర్థం చేసుకోవడమే నిజమైన గెలుపు!"
            ],
            "tags": ["ganesha story", "telugu devotional animation", "wisdom story", "moral"],
            "description": "ముల్లోకాల పరుగులో గణేశుడు తన తెలివితేటలతో ఎలా గెలిచాడో ఈ యానిమేటెడ్ కథలో చూడండి!",
        },
        "scenes": [
            _scene("deep_space", "flashman", "flying", "determined", "galaxy_spiral", "whip_pan_right", "zoom_through", "#38BDF8", "zap", "WORLD RACE!"),
            _scene("golden_temple", "sage", "thinking", "focused", "temple_diya", "z_zoom_in", "whip", "#FFD43B", "whoosh", "WHAT TO DO?"),
            _scene("golden_temple", "hero_human", "explaining", "happy", "temple_diya", "orbit_drift", "iris_wipe", "#F59E0B", "chime", "3 CIRCLES"),
            _scene("deep_space", "flashman", "shocked", "shocked", "galaxy_spiral", "impact_shake", "flash_cut", "#A78BFA", "boom", "HOW?!"),
            _scene("golden_temple", "sage", "triumph", "happy", "ancient_scroll", "tilt_reveal", "iris_wipe", "#22C55E", "chime", "PARENTS = UNIVERSE"),
            _scene("sunset_horizon", "hero_human", "triumph", "happy", "temple_diya", "orbit_drift", "page_flip", "#FFD43B", "chime", "TRUE WISDOM"),
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    # SERIES 5: COSMIC & SCIENCE HUMAN WONDER STORIES
    # ═══════════════════════════════════════════════════════════════
    {
        "id": "astronaut_silence_in_space",
        "category": "trending_news",
        "visual_style": "cosmic_wonder",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "mystery_pulse",
        "te": {
            "hook": "అంతరిక్షంలో మీ పక్కనే పేలుడు జరిగినా మీకు ఏమీ వినిపించదు!",
            "title": "వ్యోమగామి హెల్మెట్ లోపల విన్న భయంకర నిశ్శబ్దం: శూన్యపు రహస్యం!",
            "lines": [
                "భూమికి నాలుగు వందల కిలోమీటర్ల ఎత్తులో స్పేస్‌వాక్ చేస్తున్న ఒక వ్యోమగామి హఠాత్తుగా గడ్డకట్టుకుపోయాడు.",
                "తన చేతిలోని లోహపు టూల్ మరొక రాకెట్ ముక్కకు బలంగా తగిలింది — కానీ ఒక్క శబ్దం కూడా రాలేదు!",
                "ఎందుకంటే శబ్దం ప్రయాణించాలంటే గాలి లేదా నీరు లాంటి మాధ్యమం తప్పనిసరిగా ఉండాలి.",
                "అంతరిక్షం పూర్తి శూన్యం కాబట్టి, అక్కడ పది మహా నక్షత్రాలు పేలినా పిన్ పడేంత శబ్దం కూడా పుట్టదు.",
                "ఒకవేళ నీ స్నేహితుడు నీ పక్కనే ఉండి గట్టిగా అరిచినా, రేడియో వేవ్స్ లేకపోతే వినిపించదు!",
                "అందుకే వ్యోమగాములు స్పేస్‌లో హెల్మెట్లను తాకించి కదిలే వైబ్రేషన్లతో మాట్లాడుకోవాల్సిన పరిస్థితి వస్తుంది.",
                "మనం రోజూ వినే ప్రతి చిన్న శబ్దం భూమి మనకు ఇచ్చిన గాలి అనే అద్భుత వరం వల్లే సాధ్యమవుతోంది!"
            ],
            "tags": ["space silence", "astronaut story", "telugu space facts", "science story"],
            "description": "అంతరిక్షంలో శబ్దం ఎందుకు ప్రయాణించదో ఒక వ్యోమగామి అనుభవం ద్వారా చూడండి.",
        },
        "scenes": [
            _scene("deep_space", "astronaut", "floating", "shocked", "galaxy_spiral", "z_zoom_in", "zoom_through", "#38BDF8", "boom", "400 KM UP"),
            _scene("deep_space", "astronaut", "dodging", "worried", "clock_gears", "impact_shake", "flash_cut", "#EF4444", "whoosh", "ZERO SOUND!"),
            _scene("neon_lab", "scientist", "explaining", "focused", "hologram_screen", "whip_pan_left", "iris_wipe", "#00E5FF", "whoosh", "VACUUM = NO WAVE"),
            _scene("deep_space", "astronaut", "thinking", "awe", "galaxy_spiral", "orbit_drift", "whip", "#A78BFA", "chime", "TOUCH HELMET"),
            _scene("deep_space", "astronaut", "pointing", "happy", "shield", "tilt_reveal", "zoom_through", "#22C55E", "zap", "VIBRATIONS"),
            _scene("sunset_horizon", "hero_human", "triumph", "awe", "", "orbit_drift", "iris_wipe", "#FFD43B", "chime", "EARTH GIFT"),
        ],
    },
    {
        "id": "deep_sea_titanic_pressure",
        "category": "trending_facts",
        "visual_style": "cosmic_wonder",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "mystery_pulse",
        "te": {
            "hook": "నాలుగు కిలోమీటర్ల లోతులో ఒకేసారి నలభై ఏనుగులు మీద నిలబడితే!",
            "title": "సముద్రపు అగాధంలో జలాంతర్గామిని నలిపేసే అదృశ్య శక్తి!",
            "lines": [
                "సముద్ర ఉపరితలం నుండి కిందకు వెళ్తున్న ఒక అన్వేషకుడి సబ్‌మెరైన్ గోడల నుంచి కీచుమనే శబ్దం మొదలైంది.",
                "అతను నాలుగు కిలోమీటర్ల లోతుకు చేరేసరికి, బయట నీటి పీడనం ఉపరితలం కంటే నాలుగు వందల రెట్లు పెరిగింది.",
                "అంటే మీ అరచేతి అంత స్థలంపైనే నాలుగు వందల కిలోల బరువు నిరంతరం నొక్కుతూ ఉంటుంది!",
                "టైటానియం లోహంలో ఒక్క చిన్న పగులు ఉన్నా, కన్నుమూసి తెరిచేలోగా ఆ ఉక్కు కవచం కాగితంలా నలిగిపోతుంది.",
                "అలాంటి భయంకర లోతులోనూ చిన్నపాటి జెల్లీఫిష్‌లు ఏ టైటానియం కవచం లేకుండానే హాయిగా తిరుగుతున్నాయి!",
                "ఎందుకంటే వాటి శరీరంలో గాలి గదులు లేవు — పూర్తిగా ద్రవంతో నిండి ఉండటంతో బయటి పీడనాన్ని సమానం చేస్తాయి.",
                "ప్రకృతి డిజైన్ చేసిన జీవశాస్త్రం ముందు, మనిషి తయారు చేసిన ఇంజనీరింగ్ ఎప్పుడూ తలవంచాల్సిందే!"
            ],
            "tags": ["ocean pressure", "submersible story", "telugu science", "deep ocean"],
            "description": "సముద్రపు అగాధపు పీడనాన్ని జెల్లీఫిష్ ఎలా తట్టుకుంటాయో ఈ కథలో చూడండి!",
        },
        "scenes": [
            _scene("ocean_abyss", "astronaut", "floating", "worried", "hologram_screen", "z_zoom_in", "zoom_through", "#00E5FF", "boom", "4000M DEEP"),
            _scene("ocean_abyss", "astronaut", "shocked", "worried", "shield", "impact_shake", "flash_cut", "#EF4444", "boom", "400x PRESSURE"),
            _scene("neon_lab", "scientist", "explaining", "focused", "clock_gears", "whip_pan_left", "iris_wipe", "#38BDF8", "whoosh", "CRUSH ZONE"),
            _scene("ocean_abyss", "hero_human", "thinking", "awe", "galaxy_spiral", "orbit_drift", "whip", "#A78BFA", "chime", "JELLYFISH SECRET"),
            _scene("ocean_abyss", "scientist", "pointing", "happy", "hologram_screen", "z_zoom_in", "iris_wipe", "#22C55E", "chime", "NO AIR POCKETS"),
            _scene("sunset_horizon", "hero_human", "triumph", "awe", "", "tilt_reveal", "whip", "#FFD43B", "whoosh", "NATURE GENIUS"),
        ],
    },
    {
        "id": "flashman_ep5_lightning_battery",
        "category": "trending_facts",
        "visual_style": "flashman_hero",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "heroic_tension",
        "te": {
            "hook": "ఆకాశం నుంచి పడే ఒక్క మెరుపులో ఎంత వేడి ఉంటుందో తెలుసా?",
            "title": "ఫ్లాష్‌మ్యాన్ మెరుపును పట్టుకునే ప్రయత్నం: సూర్యుడి కంటే 5 రెట్లు వేడి!",
            "lines": [
                "నల్లని మేఘాల నుంచి దూసుకొస్తున్న కోటి వోల్టుల మెరుపును ఫ్లాష్‌మ్యాన్ చేతులతో అడ్డుకోబోయాడు.",
                "కానీ తన శక్తి ఉన్నప్పటికీ, మెరుపు చుట్టూ ఉండే గాలి ఉష్ణోగ్రత చూసి అతనే ఆశ్చర్యపోయాడు.",
                "ఒక్క మెరుపు పిడుగు వేడి దాదాపు ముప్పై వేల డిగ్రీల సెల్సియస్ — అంటే సూర్యుడి ఉపరితలం కంటే ఐదు రెట్లు ఎక్కువ!",
                "అదే సమయంలో ఆ వేడి వల్ల గాలి ఒక్కసారిగా వ్యాకోచించి పేలడంతోనే మనకు ఉరుము శబ్దం వినిపిస్తుంది.",
                "తెలివిగా పక్కకు తప్పుకున్న ఫ్లాష్‌మ్యాన్, మెరుపును నేలలోని రాగి లైట్నింగ్ రాడ్ వైపు మళ్లించాడు.",
                "ప్రకృతి శక్తిని మనం అడ్డుకోవడం కాదు — దాని మార్గాన్ని సురక్షితంగా మళ్లించడమే అసలు సైన్స్.",
                "ఈ భూమిపై ప్రతి సెకనుకు దాదాపు వంద మెరుపులు పడుతున్నాయని మీకు ముందే అంచనా ఉందా?"
            ],
            "tags": ["lightning facts", "flashman telugu", "thunder science", "superhero animation"],
            "description": "మెరుపు సూర్యుడి కంటే 5 రెట్లు ఎందుకు వేడిగా ఉంటుందో ఫ్లాష్‌మ్యాన్ కథలో తెలుసుకోండి!",
        },
        "scenes": [
            _scene("storm_city", "flashman", "pointing", "determined", "lightning_orb", "impact_shake", "flash_cut", "#FFD43B", "zap", "10M VOLTS!"),
            _scene("storm_city", "flashman", "shocked", "shocked", "lightning_orb", "z_zoom_in", "zoom_through", "#FF6B35", "boom", "30,000°C!"),
            _scene("deep_space", "scientist", "explaining", "awe", "galaxy_spiral", "whip_pan_left", "iris_wipe", "#FFD43B", "whoosh", "5x HOTTER THAN SUN"),
            _scene("storm_city", "flashman", "dodging", "focused", "shield", "whip_pan_right", "flash_cut", "#00E5FF", "zap", "THUNDER WAVE"),
            _scene("storm_city", "flashman", "hero_landing", "determined", "lightning_orb", "z_zoom_in", "whip", "#22C55E", "boom", "GROUNDED SAFE!"),
            _scene("sunset_horizon", "flashman", "triumph", "happy", "lightning_orb", "tilt_reveal", "iris_wipe", "#FFD43B", "chime", "100 / SECOND"),
        ],
    },
    {
        "id": "ai_human_time_capsule_2099",
        "category": "trending_news",
        "visual_style": "ai_human_drama",
        "subtitle_mode": "kinetic_safe",
        "bgm_mood": "mystery_pulse",
        "te": {
            "hook": "2099 సంవత్సరం నుంచి భూమికి వచ్చిన ఒక్క వాక్యం సందేశం!",
            "title": "టైమ్ క్యాప్సూల్‌లో దొరికిన భవిష్యత్ మానవుడి లేఖ: ఏఐ ప్రపంచం గుట్టు!",
            "lines": [
                "ల్యాబ్ తవ్వకాల్లో దొరికిన అయస్కాంత టైమ్ క్యాప్సూల్‌ను సైంటిస్ట్ మీరా ఎంతో ఆసక్తితో తెరిచింది.",
                "అందులో భవిష్యత్తులో నివసించే మనిషి రాసిన ఒకే ఒక డిజిటల్ హాలాగ్రామ్ వీడియో ప్లే అయింది.",
                "ఆ వీడియోలో ఉన్న మనిషి చెప్పాడు — మేము సర్వశక్తివంతమైన ఏఐని సృష్టించాము, ప్రతి పని యంత్రాలే చేస్తాయి.",
                "కానీ ఒక తరం తర్వాత, పుస్తకాలు చదవడం, చేతితో రాయడం, స్వంతంగా ఆలోచించడం మానేశాము.",
                "ఏదైనా అడగాలంటే యంత్రం వైపే చూడటంతో మా మేధస్సు నెమ్మదిగా మొద్దుబారిపోయింది!",
                "భవిష్యత్తు కోసం మేము పంపే ఒక్క హెచ్చరిక — టెక్నాలజీని మీ సేవకుడిగా వాడుకోండి, మీ గురువుగా మార్చుకోకండి.",
                "ఆ హాలాగ్రామ్ ముగిసిన వెంటనే మీరా తన నోట్‌బుక్ తీసి చేతితో ఆలోచనలు రాయడం మొదలుపెట్టింది!"
            ],
            "tags": ["future message", "ai human drama", "telugu sci fi story", "motivation"],
            "description": "2099 నుంచి వచ్చిన టైమ్ క్యాప్సూల్ ఏఐ యుగపు మనుషులకు ఏ హెచ్చరిక ఇచ్చిందో చూడండి.",
        },
        "scenes": [
            _scene("neon_lab", "scientist", "shocked", "awe", "microchip", "z_zoom_in", "zoom_through", "#00E5FF", "whoosh", "2099 CAPSULE"),
            _scene("clockwork_void", "ai_entity", "floating", "worried", "hologram_screen", "orbit_drift", "iris_wipe", "#A78BFA", "chime", "FUTURE MSG"),
            _scene("neon_lab", "hero_human", "thinking", "worried", "hologram_screen", "whip_pan_left", "whip", "#94A3B8", "whoosh", "LAZY MINDS"),
            _scene("courtroom", "scientist", "explaining", "determined", "ancient_scroll", "z_zoom_in", "flash_cut", "#FFD43B", "boom", "TOOL NOT MASTER!"),
            _scene("sunset_horizon", "scientist", "triumph", "happy", "ancient_scroll", "tilt_reveal", "page_flip", "#22C55E", "chime", "THINK YOURSELF"),
            _scene("neon_lab", "hero_human", "pointing", "determined", "", "orbit_drift", "whip", "#38BDF8", "whoosh", ""),
        ],
    },
]


# Procedural backup topics for infinite long-term continuity even if all curated stories + API expire
PROCEDURAL_ANGLES = [
    (
        "flashman_gravity_flip",
        "trending_facts",
        "flashman_hero",
        "భూమి గురుత్వాకర్షణ ఐదు సెకన్లు తలకిందులైతే ఏమవుతుంది?",
        "ఫ్లాష్‌మ్యాన్ గగనతల పరీక్ష: భూమి గురుత్వాకర్షణ 5 సెకన్లు మాయమైతే!",
        [
            "ఒక్కసారిగా భూమి అయస్కాంత గురుత్వాకర్షణ ఆగిపోయి, సముద్రాలు పైకి లేవడం ప్రారంభమైతే ఊహించండి!",
            "గాలిలోని ఆక్సిజన్ పొర నెమ్మదిగా అంతరిక్షం వైపు కదలడం చూసి ఫ్లాష్‌మ్యాన్ అప్రమత్తమయ్యాడు.",
            "భూమి గంటకు 1600 కిలోమీటర్ల వేగంతో తిరుగుతోంది కాబట్టి, గురుత్వాకర్షణ లేకపోతే మనం పక్కకు ఎగిరిపోతాము.",
            "ఫ్లాష్‌మ్యాన్ భూకేంద్రంలోని కోర్ అయస్కాంత చలనాన్ని మళ్లీ సమతుల్యం చేయడానికి భూగర్భంలోకి దూసుకెళ్లాడు.",
            "నాలుగు సెకన్ల లోపే తన వేగపు శక్తితో భ్రమణ తరంగాన్ని స్థిరపరిచి ప్రకృతిని మళ్లీ పట్టి ఉంచాడు.",
            "ప్రతి సెకను మన పాదాలను నేలపై ఉంచే ఆ అదృశ్య గురుత్వాకర్షణ ఎంత విలువైనదో గుర్తుందా!"
        ],
        "storm_city", "flashman", "#FFD43B",
    ),
    (
        "ai_human_honest_mirror",
        "trending_news",
        "ai_human_drama",
        "మనిషి మనసులోని అబద్ధాన్ని చదివే అద్దం ఇంట్లో ఉంటే?",
        "ఎప్పుడూ నిజం మాత్రమే చెప్పే ఏఐ అద్దం: ఒక్క కుటుంబపు ఆసక్తికర కథ!",
        [
            "టెక్ మార్కెట్లో కొత్తగా వచ్చిన ఒక స్మార్ట్ అద్దం మనిషి హార్ట్‌బీట్ చూసి అబద్ధాన్ని పట్టేస్తుంది.",
            "సంతోష్ ఆ అద్దాన్ని ఇంట్లో పెట్టిన మొదటి రోజు నుంచే చిన్న చిన్న అసత్యాలు బయటపడటం మొదలైంది.",
            "కోపంలో ఉన్నప్పుడు ప్రశాంతంగా ఉన్నానని చెబితే, అద్దం ఎరుపు రంగులో మెరిసి నిజం చూపించింది.",
            "కొద్ది రోజుల్లోనే ఇంట్లో వాదనలు తగ్గి, ఒకరి బాధను మరొకరు దాచుకోకుండా పంచుకోవడం నేర్చుకున్నారు.",
            "చివరికి ఆ అద్దం బ్యాటరీ అయిపోయినా, నిజాయితీతో మాట్లాడటం వారికి అలవాటుగా మారింది.",
            "మనుషుల మధ్య బంధాలను గట్టిపరిచేది టెక్నాలజీ కాదు — దాపరికం లేని నిజమైన సంభాషణ!"
        ],
        "neon_lab", "hero_human", "#00E5FF",
    ),
    (
        "devotional_drop_of_ocean",
        "trending_devotional",
        "historical_chronicle",
        "ఒక్క నీటి బిందువు సముద్రంతో ఎందుకు పోటీ పడకూడదు?",
        "నది చెప్పుకున్న గర్వం మరియు సముద్రపు శాంతం: ఆధ్యాత్మిక కథ!",
        [
            "కొండలపై నుంచి వేగంగా జాలువారుతున్న ఒక చిన్న వాగు, తన ప్రవాహ వేగాన్ని చూసి ఎంతో గర్వపడింది.",
            "తన దారిలోని బండరాళ్లను దాటుతూ, తానే ఈ భూమిపై అత్యంత శక్తివంతమైనదానినని అనుకుంది.",
            "చివరికి ఆ వాగు ఎంతో విశాలమైన శాంత సముద్రంలో కలిసిన క్షణంలో తన రూపాన్ని కోల్పోయింది.",
            "అప్పుడు సముద్రం మృదువుగా చెప్పింది — నది వేగంగా ప్రవహించినా, చివరికి విశ్రాంతి దొరికేది శాంతంలోనే!",
            "వేలాది నదులను తనలో కలుపుకున్న సముద్రం ఎన్నడూ తలెత్తుకు తిరగదు — అదే వినయం గొప్పతనం.",
            "జీవితంలో ఎంత ఎత్తుకు ఎదిగినా, మనలోని వినయాన్ని కోల్పోకపోతేనే అసలు గౌరవం దక్కుతుంది!"
        ],
        "golden_temple", "sage", "#FFD43B",
    ),
    (
        "history_echo_stone_pillar",
        "history",
        "historical_chronicle",
        "శత్రువు మాటలను వంద అడుగుల దూరం వినిపించే రాతి స్తంభం!",
        "ప్రాచీన రాజుల ధ్వని రహస్య గది: శత్రు కుట్రను బయటపెట్టిన శిల్పకళ!",
        [
            "వందల ఏళ్ల క్రితం ఒక కోట నిర్మించేటప్పుడు శిల్పి రాజు కోసం ప్రత్యేక అర్థచంద్రాకార గోడను కట్టాడు.",
            "ఆ గది ఒక మూలన ఎవరైనా మెల్లగా గుసగుసలాడినా, ఎదుటి మూలలో ఉన్న రాజుకు స్పష్టంగా వినిపించేది.",
            "ధ్వని తరంగాలు మృదువైన రాతి గోడల మీద పరావర్తనం చెంది, శక్తిని కోల్పోకుండా ప్రయాణించడమే దీనికి కారణం.",
            "ఒక రాత్రి మంత్రుల కుట్రను రాజు ఇదే శబ్ద గణితం సహాయంతో ముందే పసిగట్టాడు.",
            "ఆధునిక మైక్రోఫోన్లు లేని కాలంలోనే మన పూర్వీకులు ధ్వని తరంగాలను ఆయుధాలుగా మలిచారు.",
            "ఆ అద్భుతమైన కోట గోడను ఇవాళ చూసినా శాస్త్రవేత్తలు ఆశ్చర్యంతో తల ఊపుతుంటారు!"
        ],
        "ancient_fort", "warrior_queen", "#F59E0B",
    ),
]


def get_character_story(category: str, lang: str = "te", recent_titles: set[str] | None = None) -> dict | None:
    """
    Pick an unpublished character/Flashman/AI-human story with 2.5D storyboard scenes.
    Prioritizes matching category first, then expands to remaining unpublished stories,
    then constructs a timestamped episodic variation so GitHub Actions never stalls at 0 stories.
    """
    from content.dedup import clean_title, is_topic_duplicate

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

    # 1. Exact category match not yet published
    matches = []
    for st in CHARACTER_STORIES:
        if st["category"] == target and lang in st:
            t_clean = clean_title(st[lang]["title"])
            if not is_topic_duplicate(t_clean, recent_titles):
                matches.append(st)

    # 2. Cross-category character story match not yet published
    if not matches:
        for st in CHARACTER_STORIES:
            if lang in st:
                t_clean = clean_title(st[lang]["title"])
                if not is_topic_duplicate(t_clean, recent_titles):
                    matches.append(st)

    selected = matches[0] if matches else None

    if selected is not None:
        ld = selected[lang]
        title = clean_title(ld["title"])
        hook = ld["hook"]
        raw_lines = list(ld["lines"])
        spoken_lines = [hook] + raw_lines if (hook and hook[:18] not in raw_lines[0]) else raw_lines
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
            "visual_mode": "canvas_25d",
            "visual_style": selected.get("visual_style", "flashman_hero"),
            "subtitle_mode": selected.get("subtitle_mode", "kinetic_safe"),
            "bgm_mood": selected.get("bgm_mood", "heroic_tension"),
            "scenes": selected["scenes"],
            "visual_urls": [],
        }

    # 3. Procedural unique episode generator (never repeats any already-published angle!)
    from content.dedup import normalize_title
    now = datetime.now(timezone.utc)
    ep_num = int(hashlib.sha256(now.strftime("%Y%m%d%H%M").encode()).hexdigest()[:4], 16) % 900 + 100
    for sid, cat, vstyle, hook, base_title, lines, backdrop, char_type, accent in PROCEDURAL_ANGLES:
        base_norm = normalize_title(base_title)[:28]
        if any(base_norm in t for t in recent_titles):
            continue
        unique_title = f"{base_title}"[:84]
        if not is_topic_duplicate(clean_title(unique_title), recent_titles):
                spoken_lines = [hook] + lines
                scenes = [
                    _scene(backdrop, char_type, "shocked", "worried", "lightning_orb", "impact_shake", "flash_cut", accent, "boom", f"EP {ep_num}"),
                    _scene(backdrop, char_type, "running", "determined", "hourglass", "z_zoom_in", "zoom_through", accent, "zap", ""),
                    _scene("neon_lab", "scientist", "explaining", "focused", "hologram_screen", "whip_pan_left", "iris_wipe", "#00E5FF", "whoosh", "SCIENCE"),
                    _scene(backdrop, char_type, "dodging", "focused", "shield", "orbit_drift", "whip", accent, "zap", ""),
                    _scene(backdrop, char_type, "hero_landing", "determined", "lightning_orb", "z_zoom_in", "flash_cut", "#22C55E", "boom", "SOLVED"),
                    _scene("sunset_horizon", char_type, "triumph", "happy", "shield", "tilt_reveal", "iris_wipe", accent, "chime", "NEXT?"),
                ]
                return {
                    "id": f"{sid}_{ep_num}",
                    "category": cat,
                    "title": unique_title,
                    "hook": hook,
                    "script_lines": lines,
                    "full_script": " ".join(spoken_lines),
                    "tags": ["telugu stories", "flashman", "ai human stories", "shorts"],
                    "description": f"{unique_title} — OmniPulse Daily Animated Story Series",
                    "rate": "+8%",
                    "visual_mode": "canvas_25d",
                    "visual_style": vstyle,
                    "subtitle_mode": "kinetic_safe",
                    "bgm_mood": "heroic_tension",
                    "scenes": scenes,
                    "visual_urls": [],
                }
    return None
