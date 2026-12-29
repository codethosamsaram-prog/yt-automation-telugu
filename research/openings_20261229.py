"""Owner 2026-12-29 "fix both openings": Gandikota and the 1971 phone call. On the four videos with data only 36-61% still watch at 0:30.
Lines that repeated the hook, opened on a date or gave a job title and an address now carry a new true surprise. Only narration +
narration_roman (and the claims' beat lists) change: beats, pictures and clips stay. Run once: python research/openings_20261229.py"""
import json
from pathlib import Path

NEW = {
 "2026-12-27": {   # gandikota
  0: ("ఆరు రాగి విగ్రహాలు... నిప్పులో ఎంత కాల్చినా కరగలేదట! ఇది మన గండికోటలో జరిగిన కథ.",
      "Aaru raagi vigrahaalu... nippulo entha kaalchinaa karagaledhata! Idhi mana Gandikotalo jarigina katha."),
  4: ("ఇంకా షాకింగ్ విషయం... విగ్రహాలు కరగకపోతే, మీరే మంత్రం వేశారని పూజారులనే బెదిరించారట!",
      "Inkaa shocking vishayam... vigrahaalu karagakapothe, meere manthram vesaarani poojaarulane bedhirinchaarata!"),
  7: ("ఇంత పెద్ద కోటలో తుపాకులు ఎన్నో తెలుసా? రెండే రెండు! ఆ వ్యాపారే రాసుకున్నాడు.",
      "Intha peddha kotalo thupaakulu enno thelusaa? Rende rendu! Aa vyaapaare raasukunnaadu."),
  9: ("పన్నెండు వేల మంది, ఏడాదంతా వజ్రాల కోసం తవ్వారు. దొరికింది ఐదు చిన్న సంచులే! ఇదీ ఆ పుస్తకంలోనే ఉంది.",
      "Pannendu vela mandhi, edaadhanthaa vajraala kosam thavvaaru. Dhorikindhi aidhu chinna sanchule! Idhee aa pusthakamlone undhi.")},
 "2026-12-28": {   # one-call-60-lakh
  0: ("ఢిల్లీలో ఒక బ్యాంకు ఫోన్ మోగింది. ఆ ఒక్క కాల్ ఖరీదు... అరవై లక్షల రూపాయలు!",
      "Delhi lo oka bank phone mogindhi. Aa okka call khareedhu... aravai lakshala roopaayalu!"),
  2: ("నైంటీన్ సెవెంటీ వన్, మే ఇరవై నాలుగు. ఒక పెట్టె నిండా నోట్లు, బ్యాంకు వాల్ట్ నుంచి బయటికి వెళ్ళిపోయాయి!",
      "Nineteen seventy one, May iravai naalugu. Oka pette nindaa notlu, bank vault nunchi bayatiki vellipoyaayi!"),
  3: ("రాత్రికల్లా ఈ వార్త ఢిల్లీ మొత్తం పాకిపోయింది. రెండు రోజుల్లోనే పార్లమెంట్ దాకా వెళ్ళింది!",
      "Raathrikallaa ee vaartha Delhi motham paakipoyindhi. Rendu rojullone Parliament dhaakaa vellindhi!"),
  7: ("ఫోన్ ఎత్తింది చీఫ్ క్యాషియర్ మల్హోత్రా. పార్లమెంట్ స్ట్రీట్ స్టేట్ బ్యాంక్‌లో, వాల్ట్ నుంచి డబ్బు తీయగలిగే మనిషి!",
      "Phone etthindhi chief cashier Malhotra. Parliament Street State Bank lo, vault nunchi dabbu theeyagalige manishi!")},
}
CLAIMS = {"2026-12-27": [("Tavernier describes one road", 7, True), ("On 10 September 1652", 9, True), ("Tavernier writes that the Gandikota temple", 9, False)]}

for day, lines in NEW.items():
    p = Path(__file__).parents[1] / "boards" / f"{day}.json"
    raw = p.read_bytes().decode("utf-8")
    b = json.loads(raw)
    for i, (te, ro) in lines.items():
        x = b["beats"][i]
        for s in x.get("shots", []):
            assert not s.get("cue") or s["cue"] in te, (day, i, "picture cue lost", s["cue"])
        x["narration"], x["narration_roman"] = te, ro
    for start, beat, add in CLAIMS.get(day, []):
        c, = [c for c in b["claims"] if c["claim"].startswith(start)]
        c["beats"] = sorted(set(c["beats"]) | {beat} if add else set(c["beats"]) - {beat})
    nl = "\r\n" if "\r\n" in raw else "\n"
    ind = len(raw.split("\n")[1]) - len(raw.split("\n")[1].lstrip())
    p.write_bytes((json.dumps(b, ensure_ascii=False, indent=ind) + ("\n" if raw.endswith("\n") else "")).replace("\n", nl).encode("utf-8"))
