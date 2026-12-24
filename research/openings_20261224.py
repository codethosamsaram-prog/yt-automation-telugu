"""Owner 2026-12-24: openings very interesting, humble and warm. Rewrites single opening lines (narration + narration_roman);
beats, pictures, cues and facts stay. Run once: python research/openings_20261224.py"""
import json
from pathlib import Path

NEW = {
 "2026-12-23": {4: ("కానీ అందులో మనుషులు లేరు. ఎందుకో... రండి, మీతో కలిసి నేనూ తెలుసుకుంటాను.",
                    "Kaani andhulo manushulu leru. Endhuko... randi, meetho kalisi nenoo thelusukuntaanu.")},
 "2026-12-24": {2: ("నమ్మడం కష్టమే. కానీ స్కాంద పురాణంలో, ఆ వీరుడి మాటలు ఇవే. మీరే చూడండి.",
                    "Nammadam kashtame. Kaani Skaandha Puraanamlo, aa veerudi maatalu ive. Meere choodandi.")},
 "queue/voyager1": {1: ("ఏలియన్స్ ఎప్పుడైనా వింటారేమో అని, నాసా ప్రేమగా పంపిన గొంతు అది.",
                        "Aliens eppudainaa vintaaremo ani, NASA premagaa pampina gonthu adhi.")},
 "queue/sangameswaram": {2: ("నేను చెప్పడం కాదు, మీరే చూడండి. నంద్యాల జిల్లా గవర్నమెంట్ సైట్‌లోనే ఉంది.",
                             "Nenu cheppadam kaadhu, meere choodandi. Nandhyaala jillaa Government site lone undhi.")},
 "queue/ashwatthama": {0: ("అసీర్‌గఢ్ కోటలో ఒక పాత శివాలయం. తెల్లవారకముందే... అక్కడికి ఎవరో వస్తారట!",
                           "Aseergarh kotalo oka paatha Shivaalayam. Thellavaarakamundhe... akkadiki evaro vasthaarata!"),
                       1: ("శివుడికి పూలు పెట్టి, వెలుగు రాకముందే వెళ్ళిపోతారట. అదీ అక్కడి వాళ్ళ నమ్మకం.",
                           "Shivudiki poolu petti, velugu raakamundhe vellipothaarata. Adhee akkadi vaalla nammakam."),
                       3: ("ఇది నా మాట కాదు. బుర్హాన్‌పూర్ జిల్లా ప్రభుత్వ సైట్‌లోనే ఈ నమ్మకం రాసి ఉంది, చూడండి.",
                           "Idhi naa maata kaadhu. Burhanpur jilla prabhuthva site lone ee nammakam raasi undhi, choodandi.")},
 "queue/padmanabhaswamy": {4: ("ఇది కేరళ రాజధాని తిరువనంతపురం. భక్తితో, శ్రీ పద్మనాభస్వామి ఆలయంలోకి వెళ్దాం, రండి.",
                               "Idhi Kerala raajadhaani Thiruvananthapuram. Bhakthitho, Sree Padmanabhaswamy aalayamloki veldhaam, randi.")},
 "queue/gandikota": {2: ("నమ్మడం కష్టంగా ఉందా? ఆ వ్యాపారి తన సొంత డైరీలోనే ఇలా రాసుకున్నాడు.",
                         "Nammadam kashtamgaa undhaa? Aa vyaapaari thana sontha dairylone ilaa raasukunnaadu.")},
 "queue/yaganti": {5: ("భక్తుల నమ్మకాన్ని గౌరవిస్తూనే, ఒక చిన్న ప్రశ్న. ఆ నంది కొలతలు ఎక్కడ ఉన్నాయి?",
                       "Bhakthula nammakaanni gauravisthoone, oka chinna prashna. Aa Nandi kolathalu ekkada unnaayi?")},
 "queue/richest": {2: ("వినడానికి కథలా ఉంది కదా? ఆ కాలంలో రాసిన సాక్ష్యాలే ఉన్నాయి, చూడండి.",
                       "Vinadaaniki kathalaa undhi kadhaa? Aa kaalamlo raasina saakshyaale unnaayi, choodandi."),
                   3: ("ఈ రోజు మీతో కలిసి ఇరవై ఒక్క శతాబ్దాలు, అంటే రెండు వేల ఏళ్లు తిరిగొద్దాం.",
                       "Ee roju meetho kalisi iravai okka shathaabdhaalu, ante rendu vela ellu thirigoddhaam.")},
 "queue/betaal-heads": {3: ("తొందరపడకండి, కాస్త ఆలోచించండి. వెయ్యేళ్ళ నాటి సంస్కృత గ్రంథంలో ఉన్న ప్రశ్న ఇది.",
                            "Thondharapadakandi, kaastha aalochinchandi. Veyyella naati Samskrutha granthamlo unna prashna idhi.")},
 "queue/khasi": {2: ("ఎయిటీన్ ఫార్టీ ఫోర్‌లో, ఒక బ్రిటిష్ ఇంజనీర్ దీని గురించి ఇలా రాశాడు. చూడండి.",
                     "Eighteen forty fourlo, oka British engineer dheeni gurinchi ilaa raashaadu. Choodandi."),
                 3: ("కానీ ఈ వంతెనలు పెంచిన మనుషుల దగ్గర, మనం నేర్చుకోవాల్సింది ఇంకా చాలా ఉంది.",
                     "Kaani ee vanthenalu penchina manushula dhaggara, manam nerchukovaalsindhi inkaa chaalaa undhi.")},
 "queue/salarjung": {2: ("ఇలాంటివి అక్కడ ఎన్ని ఉన్నాయో తెలుసా? మ్యూజియం సొంత వెబ్‌సైట్‌లో రాసిన లెక్క చూడండి.",
                         "Ilaantivi akkada enni unnaayo thelusaa? Museum sontha website lo raasina lekka choodandi.")},
 "queue/amaravati-marbles": {2: ("వింటేనే బాధగా ఉంది కదా? జేమ్స్ ఫెర్గూసన్ అనే స్కాలర్, తన పుస్తకంలోనే రాశాడు.",
                                 "Vintene baadhagaa undhi kadhaa? James Fergusson ane scholar, thana pusthakamlone raasaadu.")},
}
for name, lines in NEW.items():
    p = Path("boards") / f"{name}.json"
    raw = p.read_text(encoding="utf-8")
    b = json.loads(raw)
    for i, (te, ro) in lines.items():
        x = b["beats"][i]
        for old, new in ((x["narration"], te), (x["narration_roman"], ro)):
            a, c = json.dumps(old, ensure_ascii=False), json.dumps(new, ensure_ascii=False)
            assert raw.count(a) == 1, (name, i, raw.count(a))
            raw = raw.replace(a, c)
    p.write_text(raw, encoding="utf-8", newline="\n")
    print(name, "ok")
