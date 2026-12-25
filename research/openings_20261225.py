"""Owner 2026-12-25 "fix the weak openings": Konark lost viewers from 95% at 7 s to 50% at 68 s, then hardly any. Lines at 0:15-1:00 that gave
an address, a name's meaning, news or a disclaimer now raise a question or move the story. Only narration + narration_roman change (plus one
label and one claim's beat list in gandikota); beats, pictures and clips stay. Run once: python research/openings_20261225.py"""
import json
from pathlib import Path

NEW = {
 "padmanabhaswamy": {
  4: ("బంగారం దొరికిన గదుల మధ్య, ఈ ఒక్కటే ఎందుకు మూసి ఉంది? రండి, భక్తితో ఆ గుడిలోకి వెళ్దాం.",
      "Bangaaram dhorikina gadhula madhya, ee okkate endhuku moosi undhi? Randi, bhakthitho aa gudiloki veldhaam."),
  5: ("ఈ గుడి కేరళ చివర్లో, సముద్రం పక్కనే. కానీ ఈ తలుపు కథ, సుప్రీంకోర్టు దాకా వెళ్ళింది!",
      "Ee gudi Kerala chivarlo, samudhram pakkane. Kaani ee thalupu katha, Supreme Court dhaakaa vellindhi!"),
  9: ("తలుపు దగ్గరికి వెళ్ళే ముందు... ఆ పాము ఎవరో తెలియాలి. ఈ ఊరి పేరులోనే ఒక క్లూ ఉంది.",
      "Thalupu dhaggariki velle mundhu... aa paamu evaro theliyaali. Ee oori perulone oka clue undhi."),
  10: ("తిరువనంతపురం అంటే అనంత పద్మనాభుడి నేల. ఆ అనంతుడు అంటే... వెయ్యి పడగల పాము!",
       "Thiruvananthapuram ante Anantha Padmanabhudi nela. Aa Ananthudu ante... veyyi padagala paamu!"),
  11: ("ఏడు ఎకరాల గుడి, ఎనిమిది ద్వారాలు. కానీ అందరి కళ్ళూ... ఆ ఒక్క తలుపు మీదే!",
       "Edu ekaraala gudi, enimidhi dhvaaraalu. Kaani andhari kalloo... aa okka thalupu meedhe!")},
 "yaganti": {
  7: ("ఇదే ఎర్రమల కొండల మధ్య యాగంటి. ఇక్కడ వింత... నంది ఒక్కటే కాదు!",
      "Idhe Erramala kondala madhya Yaganti. Ikkada vintha... Nandi okkate kaadhu!"),
  8: ("మామూలుగా శివుడు లింగంగా ఉంటాడు కదా? ఇక్కడ మాత్రం పార్వతితో కలిసి, ఒకే రాతి విగ్రహం!",
      "Maamoolugaa Shivudu lingamgaa untaadu kadhaa? Ikkada maathram Paarvathitho kalisi, oke raathi vigraham!"),
  9: ("ఏడాది పొడవునా ఒక్క రోజు కూడా ఆగని నీళ్ళు, ఈ కొండ కింద నుంచే వస్తాయి!",
      "Edaadhi podavunaa okka roju kuudaa aagani neellu, ee konda kindha nunche vasthaayi!"),
  12: ("మరి నంది నిజంగా పెరుగుతోందా? చివర్లో ఒక షాకింగ్ ఆన్సర్ మీకోసం ఉంది.",
       "Mari Nandi nijamgaa peruguthondhaa? Chivarlo oka shocking answer meekosam undhi.")},
 "gandikota": {
  6: ("లోయ అంచున నిలబడిన కోట ఇది. మూడు నెలల పాటు... ఒక సైన్యానికే చుక్కలు చూపించింది!",
      "Loya anchuna nilabadina kota idhi. Moodu nelala paatu... oka sainyaanike chukkalu choopinchindhi!"),
  8: ("ఈ కోట పైకి వెళ్ళే దారి... ఒక్కటే! మరి శత్రువులు లోపలికి ఎలా వచ్చారు?",
      "Ee kota paiki velle dhaari... okkate! Mari shathruvulu lopaliki elaa vachchaaru?")},
 "khasi": {
  10: ("కానీ వేర్లతోనే ఎందుకు? మనలా చెక్కతోనో, ఇనుముతోనో కట్టుకోవచ్చు కదా?",
       "Kaani verlathone endhuku? Manalaa chekkathono, inumuthono kattukovacchu kadhaa?"),
  11: ("ఎందుకంటే ఇక్కడ వాన మామూలుగా పడదు. మేఘాలయ అంటేనే... మేఘాల ఇల్లు!",
       "Endhukante ikkada vaana maamoolugaa padadhu. Meghaalaya antene... meghaala illu!")},
 "richest": {
  6: ("కానీ రెండు వేల ఏళ్ల కిందటి సంపదని ఎలా లెక్కపెడతాం? బ్యాంక్ స్టేట్‌మెంట్ లేదు కదా!",
      "Kaani rendu vela ella kindhati sampadhani elaa lekkapedathaam? Bank statement ledhu kadhaa!"),
  7: ("అందుకే ఆ కాలం వాళ్ళు రాసిన మాటలే మన సాక్ష్యం. లెక్కలు మాత్రం అంచనాలే.",
      "Andhuke aa kaalam vaallu raasina maatale mana saakshyam. Lekkalu maathram anchanaale."),
  9: ("ఎంత డబ్బు పంచాడో... ఆయనే స్వయంగా లెక్క రాసి పెట్టాడు. దాని పేరు రెస్ గెస్టే.",
      "Entha dabbu panchaado... aayane svayamgaa lekka raasi pettaadu. Dhaani peru Res Gestae.")},
 "salarjung": {
  8: ("మొఘల్ చక్రవర్తుల కత్తులు ఇక్కడికి ఎలా వచ్చాయి? ఒక్కో రహస్యం విప్పి చూద్దాం.",
      "Mughal chakravarthula katthulu ikkadiki elaa vachchaayi? Okko rahasyam vippi choodhdhaam."),
  9: ("ఈ రహస్యాలన్నీ దాగి ఉన్నది... చార్మినార్‌కి కొన్ని నిమిషాల దూరంలోనే!",
      "Ee rahasyaalannee dhaagi unnadhi... Charminar ki konni nimishaala dhooramlone!")},
 "sangameswaram": {
  8: ("ఈ డ్యామ్ నీళ్ళు ఆ రెండు గుళ్ళ వైపే వచ్చాయి. తర్వాత ఏం జరిగింది?",
      "Ee dam neellu aa rendu gulla vaipe vachchaayi. Tharvaatha em jarigindhi?")},
 "amaravati-marbles": {
  6: ("అమరావతి ఈ రోజు మన రాజధాని. కానీ దాని పాత గొప్పతనం ఏంటో తెలుసా?",
      "Amaraavathi ee roju mana raajadhaani. Kaani dhaani paatha goppathanam ento thelusaa?"),
  7: ("ఇది బౌద్ధ వారసత్వం ఉన్న నేల. ఆ వారసత్వం ముక్కలు మాత్రం... లండన్‌లో ఉన్నాయి.",
      "Idhi Bauddha vaarasathvam unna nela. Aa vaarasathvam mukkalu maathram... London lo unnaayi."),
  10: ("ఈ రాళ్ళు అంత దూరం ఎలా వెళ్ళాయి? తప్పు బ్రిటిష్ వాళ్ళదేనా... మనది కూడానా?",
       "Ee raallu antha dhooram elaa vellaayi? Thappu British vaalladhenaa... manadhi koodaanaa?"),
  11: ("దానికి ముందు... మనం ఏం పోగొట్టుకున్నామో చూడండి.",
       "Dhaaniki mundhu... manam em pogottukunnaamo choodandi.")},
 "ashwatthama": {
  5: ("కల్కి సినిమాలో చూసిన అశ్వత్థామ గుర్తున్నాడా? అసలు కథలో అతను చేసింది ఇంకా భయంకరం.",
      "Kalki cinemaalo choosina Ashwatthaama gurthunnaadaa? Asalu kathalo athanu chesindhi inkaa bhayankaram.")},
}
total = 0
for name, lines in NEW.items():
    p = Path("boards/queue") / f"{name}.json"
    raw = p.read_bytes().decode("utf-8")
    b = json.loads(raw)
    for i, new in lines.items():
        x = b["beats"][i]
        for old, n in zip((x["narration"], x["narration_roman"]), new):
            a = json.dumps(old, ensure_ascii=False)
            assert raw.count(a) == 1, (name, i, raw.count(a))
            raw = raw.replace(a, json.dumps(n, ensure_ascii=False))
        total += 1
    b2 = json.loads(raw)
    if name == "gandikota":     # the ₹77.91 crore stays in the story at beat 127, only its early mention is gone
        a = '"₹77.91 CRORE"'
        k = next(i for i, x in enumerate(b2["beats"]) if a.strip('"') in json.dumps(x, ensure_ascii=False))
        assert k == 6, k
        raw = raw.replace(a, '"GANDIKOTA FORT"', 1)
        c = next(c for c in b2["claims"] if 6 in c["beats"])
        assert c["beats"] == [6, 127]
        import re
        raw, n = re.subn(r'("beats": \[\s*)6,\s*127(\s*\])', r"\g<1>127\2", raw)
        assert n == 1, n
    json.loads(raw)
    p.write_bytes(raw.encode("utf-8"))
print(total, "lines rewritten in", len(NEW), "scripts")
