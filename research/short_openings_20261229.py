"""One-off 2026-12-29: first lines of queued Shorts that a new viewer could not place. Same facts, pictures and clips."""
import json

NEW = {
    "temples-under-sand": {
        78: ("ఇసుక ఒక గుడిని దాదాపు మింగేసింది! కీర్తినారాయణ గుడి గోపురం పైభాగం మాత్రమే, వందేళ్ళ క్రితం కనిపించేది.",
             "Isuka oka gudini dhaadhaapu mingesindhi! Keerthinaaraayana gudi gopuram paibhaagam maathrame, vandhella kritham kanipinchedhi."),
        123: ("శాపంలో చెప్పిన సుడిగుండం, నిజంగానే ఉంది! కావేరిలో, మాలంగి అనే ఊరి దగ్గర.",
              "Shaapamlo cheppina sudigundam, nijamgaane undhi! Kaaverilo, Maalangi ane oori dhaggara."),
    },
    "palace-treasure-on-the-run": {
        66: ("చైనా రాజుల ఖజానా... ఒక లైబ్రరీ కింద దాక్కుంది! చాంగ్షా అనే ఊళ్ళో, దక్షిణానికి పంపిన పెట్టెలు అవి.",
             "China raajula khajaanaa... oka library kindha dhaakkundhi! Changsha ane oollo, dhakshinaaniki pampina pettelu avi."),
        79: ("చైనా ఖజానా పైన... స్వీడన్ జెండా! ఒక గోదాము పైకప్పు మీద పెట్టారు. ఎందుకు?",
             "China khajaanaa paina... Sweden jenda! Oka godhaamu paikappu meedha pettaaru. Endhuku?"),
        88: ("కొండ దారుల్లోకి చైనా ఖజానా బయలుదేరింది! లారీలతో ఒక యువకుడు, పేరు నా జీలియాంగ్.",
             "Konda dhaarulloki China khajaanaa bayaludherindhi! Laareelatho oka yuvakudu, peru Na Zhiliang."),
        108: ("చైనా ఖజానాలో ఎన్ని పెట్టెలు పోయాయి? పదేళ్ళ పరుగు తర్వాత, మ్యూజియం స్టాఫ్ లెక్క పెట్టారు. ఎన్ని పగిలాయి?",
              "China khajaanaalo enni pettelu poyaayi? Padhella parugu tharvaatha, museum staff lekka pettaaru. Enni pagilaayi?"),
    },
}

for slug, lines in NEW.items():
    path = f"boards/queue/{slug}.json"
    raw = open(path, encoding="utf-8").read()
    beats = json.loads(raw)["beats"]
    for i, (te, roman) in lines.items():
        for key, new in (("narration", te), ("narration_roman", roman)):
            old = json.dumps(beats[i][key], ensure_ascii=False)
            assert raw.count(old) == 1, (slug, i, key, raw.count(old))
            raw = raw.replace(old, json.dumps(new, ensure_ascii=False))
    open(path, "w", encoding="utf-8").write(raw)
