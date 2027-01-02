"""Builds boards/queue/ghazi-vizag.json (the owner's pick of 2 Jan 2027, key 2027-01-02:ghazi-vizag).

    python research/build_ghazi-vizag_board.py [queue_order]

ANGLE: one night at Vizag. A clock under the sea stops at 12:15, the city runs out thinking of an earthquake. A trap of false
information brought the Pakistani submarine Ghazi, hunting INS Vikrant, to our harbour; an old destroyer played the bait.
The Navy credits the destroyer's two depth charges; the wreck and later readers raise three doubts. The viewer chooses.

PROOF (2 Jan 2027): written by the cloud session, which could not open web.archive.org; the same evening the archived pages (Indian Defence
Review 1 + 2, Sify, Times of India) were opened from another computer, every quote read word for word, and the rations, the telegram, the Karachi
signal, the lifebelt, the diver, the eggs and the lost papers added. Left out: the General's phone call and the 2024 rescue vehicle.
PHOTOS: only the ten Commons files whose size and licence were read before Commons answered 429; the rest are AI stills.
Both crews did their duty: no mocking, no gore, the dead get one quiet line. Never says the Navy lied.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from board_dsl import Board, check, geomap, split

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 1
b = Board(avoid="text, letters, numbers, logos, flags, watermarks, cartoon look, neon glow, light beams, magic glow, famous faces, gore, dead bodies, "
                "modern ships, modern buildings, nuclear submarine, missiles")
S = b.ai


def B(*a, **k):
    b.beat(*a, **k)


def P(name, cue=""):
    """One exact Commons file whose size and licence were read ('#15' = a wide close-up starting 15% down)."""
    return {**b.photo("File:" + name, cue), "pick": 1}


def F(q, n, fallback, cue=""):
    return {**b.film(q, "File:" + fallback, cue), "footage_pick": n, "pick": 1}


def clip(t0, t1, t2, cam, phys, snd, hero=False):
    return dict(clip=(t0, t1, t2, cam, phys, snd), frm="still", hero=hero)


# ---- photos (size and licence read on Commons, 2 Jan 2027)
D1, D2 = "USS Diablo (SS-479) in Cape Cod Canal.jpg", "Ussdiablo.jpg"            # the real submarine under its first, American name (PD)
ROT = "HMS Rotherham 1942 IWM FL 10240.jpg"                                      # the British destroyer that India later named Rajput (PD)
VIC = "Victory at sea monument on Vizag beach road.jpg"                         # the 1971 war memorial, Vizag beach road (CC BY-SA 4.0)
K = {n: f"Interior of INS Kursura (S20), the submarine museum in Vizag {n:02d}.jpg" for n in (1, 2, 3, 6, 8, 9)}   # ANOTHER submarine: only for "inside a submarine"

# ---- sources (all opened 2 Jan 2027)
IITK = "https://cse.iitk.ac.in/users/amit/books/hiranandani-2000-transition-to-triumph.html"   # excerpts of Hiranandani, Transition to Triumph (Navy HQ's official history) quoting Krishnan
GV = "https://www.gvmc.gov.in/static_content/History.jsp"
BR = "https://www.bharat-rakshak.com/navy/history/1971war/ghazi-sinking/"
IP = "http://indpaedia.com/ind/index.php/PNS_Ghazi"
RD = "http://www.rediff.com/news/2007/jan/22inter.htm"
IE = "https://indianexpress.com/article/india/latest-news/in-1971-war-pak-sub-sunk-for-unknown-reasonsexnavy-chief/"
WI = "https://m.thewire.in/article/security/1971-series-indian-navy-bangladesh-war-stellar-role-arun-prakash"
I1 = "https://web.archive.org/web/2017/http://www.indiandefencereview.com/spotlights/1971-war-the-sinking-of-the-ghazi/"     # long extracts of Krishnan's book and the official history
I2 = "https://web.archive.org/web/2017/http://www.indiandefencereview.com/spotlights/1971-war-the-sinking-of-the-ghazi/2/"   # officers and divers in their own words
SI = "https://web.archive.org/web/20100528130109/http://sify.com/news/the-truth-behind-the-navy-s-sinking-of-ghazi-news-columns-kfztj3bhjeh.html"
TI = "https://web.archive.org/web/20100514003739/http://timesofindia.indiatimes.com/india/Now-no-record-of-Navy-sinking-Pakistani-submarine-in-1971/articleshow/5919209.cms"
N1 = "https://www.thenews.com.pk/print/170120-Pak-submarine-disaster-in-1971-remains-a-mystery"
UB = "https://uboat.net/allies/warships/ship/5903.html"

# ---- looks
TOWN = dict(setting="a quiet Indian seaside town of 1971 on the Andhra coast at night, tiled roofs, coconut palms, a low hill with a dark lighthouse", weather="warm still night, light sea breeze",
            light="no street lights, only one small oil lamp glow in a window, steady", grade="faded 1970s colour film, deep blue and warm amber", people="no people visible")
HOME = dict(setting="a simple Telugu home of 1971, lime-washed walls, a wooden table, an open window to the sea", weather="warm night, a curtain moving in the sea breeze",
            light="one small kerosene lamp on the table, steady warm light", grade="faded 1970s colour film, warm amber and deep shadow", people="no people visible")
NIGHTSEA = dict(setting="the open Bay of Bengal off the Andhra coast at night, a dark line of hills on the horizon, no lights anywhere", weather="calm night sea, thin cloud, no moon",
                light="very dim starlight, steady to the end", grade="deep blue-black, realistic night photo, fine grain", people="no people visible")
UNDER = dict(setting="under the sea off an Indian port, murky green water, a soft muddy seabed about forty metres down", weather="still water, slow drifting silt",
             light="dim green daylight from far above, steady to the end", grade="murky green and grey, realistic underwater photo", people="no people visible")
SUBIN = dict(setting="inside a cramped 1940s American-built diesel submarine, round steel hatches, valves, pipes and gauges on curved walls", weather="still air indoors",
             light="dim red night lighting, steady", grade="dark red and steel grey, realistic photo, fine grain", people="sailors in plain blue working clothes seen only from behind, faces not visible")
SHIPN = dict(setting="an old grey 1940s destroyer with two funnels at sea off an Indian port at night, all its lights switched off", weather="calm dark sea, light wind",
             light="faint starlight only, steady to the end", grade="deep blue-grey, realistic night photo, fine grain", people="no people visible")
OPS = dict(setting="a naval operations room in India in 1971, a large wall chart of the coast, a teleprinter, black telephones, steel desks", weather="still air indoors",
           light="white tube lights and one desk lamp", grade="faded 1970s colour film, green and cream", people="Indian naval officers in white uniforms seen only from behind, faces not visible")
COVE = dict(setting="a quiet hidden tropical island cove far out in the Bay of Bengal, green hills, calm lagoon water", weather="light morning mist over the water",
            light="soft early morning light", grade="natural muted green and blue, realistic photo", people="no people visible")
STUDY = dict(setting="a plain study room of a retired Indian naval officer, a wooden desk, old files and a closed hardcover book, a window to the sea", weather="still air indoors",
             light="soft afternoon window light", grade="warm natural colours, realistic photo", people="no people visible")
SUB = "a long low dark grey 1940s diesel submarine with a tall narrow conning tower, about ninety metres long"
DD = "an old grey 1940s destroyer with two funnels and a raked bow"

# ================================================================ 0 twelve fifteen
b.look(search="File:" + D1, **TOWN)
B("night", "వైజాగ్, అర్ధరాత్రి పన్నెండుంబావు. సముద్రం వైపు నుంచి ఒక భయంకరమైన శబ్దం వచ్చింది.", "Vizag, ardharaathri pannendumbaavu. Samudram vaipu nunchi oka bhayankaramaina shabdam vachindi.", 0, [
    S("a dark seaside town of tiled roofs and palms beside a black sea, one tiny lamp in a window", "the moment the sound rolls in from the sea", "palm fronds, wet roofs, a thin line of surf",
      "wide shot from a low hill, 28 mm lens", label="VIZAG, 12:15 AM",
      **clip("the dark town sleeps beside the black sea.", "the palm fronds tremble in a sudden gust of air.", "the small lamp flame in the window flickers and steadies.", "locked camera, very slow push in",
             "gentle wind in the leaves, still roofs", "a deep distant boom, then sea wind", hero=True))])
B("quake", "ఇళ్ళలో ఉన్న వేల మంది బయటికి పరిగెత్తారు. భూకంపం వచ్చిందనుకున్నారు.", "Illalo unna vela mandi bayatiki parigetthaaru. Bhookampam vachindanukunnaaru.", 0, [
    S("a narrow lane of old houses at night with open wooden doors and a few small dark figures far away stepping out", "everyone comes out at once", "open doors, a bicycle, a dog looking up",
      "medium wide shot, 35 mm lens", label="EARTHQUAKE?", te="భూకంపమా?", people="a few small far-away silhouettes in lungis and saris, faces not visible")])
B("radio", "ఆ రాత్రి చాలా మంది రేడియో దగ్గర కూర్చుని, ప్రధానమంత్రి ప్రసంగం కోసం ఎదురుచూస్తున్నారు.", "Aa raathri chaalaa mandi radio daggara koorchuni, pradhaanamanthri prasangam kosam edurucho osthunnaaru.".replace("o o", "oo"), 0, [
    {**S("an old wooden valve radio glowing softly on a table beside a kerosene lamp", "waiting for one voice", "round dial, woven speaker cloth, a steel tumbler", "close-up, 50 mm lens", **HOME),
     "inset": {"search": "File:" + D2, "pick": 1}}])
B("clock", "అదే క్షణం... సముద్రం అడుగున ఒక గడియారం ఆగిపోయింది.", "Ade kshanam... samudram aduguna oka gadiyaaram aagipoyindi.", 0, [
    S("a small round brass clock fixed on a curved steel wall among pipes and gauges", "the hands stop at a quarter past twelve", "brass rim, cracked glass, one drop of water", "tight close-up, 85 mm lens",
      label="CLOCK STOPPED", te="ఆగిన గడియారం", **SUBIN,
      **clip("the small brass clock ticks on the steel wall.", "the thin second hand slows down.", "the second hand stops still, a drop of water runs down the glass.", "locked camera",
             "tiny hand movement only, nothing else moves", "one last tick, then silence", hero=True))], reveal=True)
B("whose", "ఆ గడియారం ఒక పాకిస్తాన్ సబ్‌మెరైన్‌ది. పేరు ఘాజీ.", "Aa gadiyaaram oka Pakistan submarine di. Peru Ghazi.", 0, [P(D1)])
B("why", "అది ఇంత దూరం వచ్చింది ఒకే ఒక్క షిప్ కోసం. మరి దాన్ని ముంచింది ఎవరు?", "Adi intha dooram vachindi oke okka ship kosam. Mari daanni munchindi evaru?", 0, [
    S(SUB + " gliding just under a dark sea surface, only the top of its tower visible", "the hunter far from home", "thin wake, slick black water", "high three-quarter angle, 28 mm lens", label="WHO SANK IT?", te="ఎవరు ముంచారు?", **NIGHTSEA)])
B("humble", "నమ్మడం కష్టమే... ఈ ప్రశ్నకి ఎవరూ ఒకే జవాబు ఇవ్వలేకపోయారు. రండి, కలిసి వెతుకుదాం.", "Nammadam kashtame... ee prashnaki evaroo oke javaabu ivvalekapoyaaru. Randi, kalisi vethukudaam.", 0, [P(VIC)])
B("promise", "నేవీ దగ్గర ఒక జవాబు ఉంది. శిథిలం దగ్గర ఇంకో జవాబు. వీడియో చివరికి మూడు జవాబులూ మీ ముందు ఉంటాయి.", "Navy daggara oka javaabu undi. Shithilam daggara inko javaabu. Video chivariki moodu javaabuloo mee mundu untaayi.", 0, [
    F("sea waves", 1, D1 + "#5")])

# ================================================================ 1 the hunter
b.look(search="File:" + D2, **NIGHTSEA)
B("hunter", "పాకిస్తాన్ సబ్‌మెరైన్ ఘాజీ, మొదట అమెరికాలో పుట్టింది. దాని పని అమెరికా నేవీలోనే మొదలైంది.", "Pakistan submarine Ghazi, modata America lo puttindi. Daani pani America Navy lone modalaindi.", 1, [P(D2 + "#5")])
B("diablo", "అప్పుడు దాని పేరు డయాబ్లో. పాకిస్తాన్ చేతికి వచ్చాక, పేరు ఘాజీ అయింది.", "Appudu daani peru Diablo. Pakistan chethiki vachaaka, peru Ghazi ayindi.", 1, [P(D1 + "#15")])
B("tons", "బరువు ఇరవై ఐదు వందల టన్నులు. అంటే దాదాపు రెండు వందల యాభై లారీల లోడు.", "Baruvu iravai aidu vandala tonnulu. Ante daadaapu rendu vandala yaabhai lorry la load.", 1, [
    S("a long line of old loaded Indian lorries on a straight highway stretching to the horizon", "as heavy as a whole line of lorries", "painted lorry backs, dust, a long straight road",
      "high wide shot, 35 mm lens", label="2,500 TONS", setting="a straight Andhra highway through flat fields", weather="clear dry afternoon", light="warm low sun",
      grade="natural warm colours, realistic photo", people="no people visible")])
B("long", "దానికి ఒక పెద్ద బలం ఉంది. చాలా దూరం, చాలా రోజులు సముద్రంలో తిరగగలదు.", "Daaniki oka pedda balam undi. Chaalaa dooram, chaalaa rojulu samudramlo thiragagaladu.", 1, [P(D2 + "#15")])
B("mission", "నైన్టీన్ సెవెంటీ వన్ చలికాలం. దానికి ఒకే ఒక్క టార్గెట్ ఇచ్చారు. ఏంటది?", "Nineteen seventy one chalikaalam. Daaniki oke okka target ichaaru. Entadi?", 1, [
    S("a large paper sea chart of the Indian coast on a steel table with a pair of brass dividers resting on it", "one target is marked", "brass dividers, a pencil, a coffee ring", "top-down close shot, 50 mm lens",
      label="ONE TARGET", te="ఒకే టార్గెట్", **OPS)])
B("vikrant", "మన ఎయిర్‌క్రాఫ్ట్ క్యారియర్, ఐ ఎన్ ఎస్ విక్రాంత్. నేవీకి అది ఒక తేలే కోట లాంటిది.", "Mana aircraft carrier, I N S Vikrant. Navy ki adi oka thele kota laantidi.", 1, [
    S("a grey 1960s aircraft carrier with a flat deck and a small island tower, a few propeller fighter planes parked on deck", "the ship the hunter wants", "wet deck, folded wings, calm sea around",
      "wide shot from low over the water, 28 mm lens", label="TARGET: VIKRANT", setting="the open Bay of Bengal in daylight", weather="calm sea, high thin clouds", light="soft morning sun",
      grade="faded 1970s colour film, natural blue and grey", people="no people visible")])
B("carrier", "క్యారియర్ అంటే సముద్రం మీద తేలే ఒక ఎయిర్‌పోర్ట్. విమానాలు దాని మీదే లేచి, దాని మీదే దిగుతాయి.", "Carrier ante samudram meeda thele oka airport. Vimaanaalu daani meede lechi, daani meede digutaayi.", 1, [
    F("aircraft carrier", 1, ROT + "#5")])
B("why_v", "అందుకే దాని మీద గురి. విక్రాంత్ ఉంటే, తూర్పు సముద్రంలో మన చేయి పైనే.", "Anduke daani meeda guri. Vikrant unte, thoorpu samudramlo mana cheyi paine.", 1, [
    S("the flat grey deck of an aircraft carrier at dawn with one propeller fighter plane ready at the bow", "why the hunter wants it", "deck lines, a folded wing, spray at the bow",
      "low angle along the deck, 24 mm lens", setting="the deck of a 1960s carrier in the Bay of Bengal", weather="fresh sea wind", light="pale dawn light", grade="faded 1970s colour film",
      people="no people visible")])
B("far", "అందుకే ఘాజీని చాలా దూరం పంపారు. పాకిస్తాన్ నుంచి చుట్టూ తిరిగి, మన తూర్పు తీరానికి.", "Anduke Ghazi ni chaalaa dooram pampaaru. Pakistan nunchi chuttoo thirigi, mana thoorpu theeraaniki.", 1,
  scene=geomap([((66.99, 24.86), "KARACHI", 0.3), ((79.86, 6.93), "SRI LANKA", 1.6), ((83.30, 17.69), "VISAKHAPATNAM", 2.8)],
               [((66.99, 24.86), (79.5, 5.5), 0.6), ((79.5, 5.5), (83.30, 17.69), 1.9)]), search="File:" + D1)
B("miles", "ఆ ప్రయాణం దాదాపు మూడు వేల మైళ్ళు. అంటే హైదరాబాద్ నుంచి ఢిల్లీకి మూడు సార్లు వెళ్ళినంత.", "Aa prayaanam daadaapu moodu vela maillu. Ante Hyderabad nunchi Delhi ki moodu saarlu vellinantha.", 1, [
    S("an empty long railway line running straight across flat Indian plains to the horizon", "a journey of thousands of kilometres", "steel rails, gravel, telegraph poles", "low wide shot, 24 mm lens",
      label="3,000 MILES", setting="flat Deccan plains", weather="hazy afternoon", light="soft sun through haze", grade="natural warm colours, realistic photo", people="no people visible")])
b.look(search="File:" + D2, **UNDER)
B("silent", "నీళ్ళ కింద, నిశ్శబ్దంగా. పైన ఉన్న ఎవరికీ కనిపించకుండా.", "Neella kinda, nishabdamgaa. Paina unna evarikee kanipinchakundaa.", 1, [
    S(SUB + " moving slowly through deep green water", "unseen from above", "drifting specks in the water, faint light from the surface", "side view, 35 mm lens",
      **clip("the long dark submarine glides slowly through green water.", "small specks drift past its hull.", "the submarine slides on, its tail fading into the murk.", "slow pan following the hull",
             "slow heavy gliding, tiny drifting particles", "deep low hum of water"))])
B("surface", "పగలు లోతుల్లో దాక్కుంటుంది. బ్యాటరీ ఛార్జ్ చేసుకోవడానికి, చీకట్లో మాత్రమే పైకి వస్తుంది.", "Pagalu lothullo daakkuntundi. Battery charge chesukovadaaniki, cheekatlo maathrame paiki vasthundi.", 1, [
    S(SUB + " lying low on a black night sea, only its deck and tower above the water", "it comes up only in the dark", "wet deck, faint exhaust haze, black water", "wide shot, 35 mm lens", label="ONLY AT NIGHT", te="రాత్రి మాత్రమే", **NIGHTSEA)])
b.look(search="File:" + K[1], **SUBIN)
B("inside", "లోపల ఇరుకైన దారులు, పైపులు, ఎర్రటి లైట్లు. గాలి కూడా బరువుగా ఉంటుంది.", "Lopala irukaina daarulu, pipulu, errati lightlu. Gaali kooda baruvugaa untundi.", 1, [P(K[1])])
B("batt", "నీళ్ళ కింద నడవడానికి పెద్ద బ్యాటరీలు. ఈ బ్యాటరీలని గుర్తుపెట్టుకోండి, కథలో మళ్ళీ వస్తాయి.", "Neella kinda nadavadaaniki pedda batteryelu. Ee batteryelani gurthupettukondi, kathalo mallee vasthaayi.", 1, [
    S("rows of big old black submarine battery cells under a steel floor hatch, thick copper cables between them", "the heart that moves it under water", "copper cables, steel floor plates, a small warning lamp",
      "high angle close shot, 35 mm lens", label="BATTERIES", te="బ్యాటరీలు")])
B("armed", "ముందు భాగంలో టార్పిడోలు ఉంటాయి. ఈసారి వాటితో పాటు మైన్స్ కూడా ఉన్నాయని తర్వాత అంచనా వేశారు.", "Mundu bhaagamlo torpedolu untaayi. Eesaari vaatitho paatu mines kooda unnaayani tharvaatha anchanaa veshaaru.", 1, [P(K[2])])
B("mine", "మైన్ అంటే సముద్రంలో దాచిపెట్టే బాంబు. షిప్ దగ్గరికి రాగానే పేలుతుంది.", "Mine ante samudramlo daachipette bomb. Ship daggariki raagaane peluthundi.", 1, [
    S("one round dark sea mine lying on a muddy seabed in murky green water", "a hidden bomb under the sea", "rust, silt, a few small fish", "low close shot, 35 mm lens", label="SEA MINE", te="సముద్రపు బాంబు", **UNDER)])
B("q1", "ఇంత పెద్ద వేటగాడు వస్తుంటే, మన నేవీ ఏం చేసింది? ఇక్కడే ట్విస్ట్ మొదలైంది.", "Intha pedda vetagaadu vasthunte, mana Navy em chesindi? Ikkade twist modalaindi.", 1, [P(K[3])])

# ================================================================ 2 a trap made of words
b.look(search="File:" + VIC, **OPS)
B("knew", "మన నేవీకి అర్థమైపోయింది. ఘాజీ విక్రాంత్ కోసమే వస్తోంది.", "Mana Navy ki ardhamaipoyindi. Ghazi Vikrant kosame vasthondi.", 2, [
    S("a naval officer from behind leaning over a wall chart of the Bay of Bengal, one finger on it", "the hunter's target is clear", "pins on the chart, a teleprinter roll", "over-the-shoulder shot, 35 mm lens",
      label="HUNTING VIKRANT", te="విక్రాంత్ వేట")])
b.look(search="File:" + VIC, **COVE)
B("hide", "వెంటనే ఒక పెద్ద నిర్ణయం. విక్రాంత్‌ని దూరంగా, ఒక సీక్రెట్ చోటికి తీసుకెళ్ళి దాచేశారు.", "Ventane oka pedda nirnayam. Vikrant ni dooramgaa, oka secret chotiki theesukelli daacheshaaru.", 2, [
    S("a grey aircraft carrier far away at anchor in a calm green lagoon between hills, mist on the water", "hidden far from every eye", "still water, green hills, thin mist", "very wide shot from a hill, 50 mm lens",
      label="SECRET COVE", te="రహస్య తీరం",
      **clip("the grey carrier rests far off in the calm lagoon.", "thin mist drifts slowly across the water.", "the mist thins, the carrier still and small between the hills.", "locked camera",
             "slow drifting mist, still water", "soft birds, light wind"))])
B("cove", "అక్కడ ఒక పెద్ద షిప్ ఉందని ఎవరికీ తెలియదు. చుట్టూ కొండలు, ప్రశాంతమైన నీళ్ళు.", "Akkada oka pedda ship undani evarikee theliyadu. Chuttoo kondalu, prashaanthamaina neellu.", 2, [
    S("a quiet green hill above a calm lagoon, the water smooth like glass", "nobody would look here", "palm trees, still water, a white heron", "wide shot, 35 mm lens")])
B("but", "కానీ దాచేస్తే సరిపోదు. శత్రువు ఇంకెక్కడో వెతకాలి కదా?", "Kaani daachesthe saripodu. Shathruvu inkekkado vethakaali kadaa?", 2, [F("sea waves", 3, D2)])
b.look(search="File:" + VIC, **OPS)
B("lie", "అప్పుడు వేశారు ఒక వల. తుపాకులతో కాదు, ఇన్ఫర్మేషన్‌తో వేసిన వల.", "Appudu veshaaru oka vala. Thupaakulatho kaadu, information tho vesina vala.", 2, [
    S("a fishing net spread on a wooden table under a desk lamp in a dark naval office", "a trap made of information", "knotted net, a telephone, a file", "medium close shot, 50 mm lens", label="THE TRAP", te="వల")])
B("misinfo", "శత్రువుకి ఒక తప్పుడు వార్త వెళ్ళింది. విక్రాంత్ వైజాగ్‌లోనే ఉంది అని.", "Shathruvuki oka thappudu vaartha vellindi. Vikrant Vizag lone undi ani.", 2, [
    S("a teleprinter printing a long paper roll in a dim naval office", "a false message goes out", "paper roll curling to the floor, a steel desk", "close shot, 50 mm lens", label="FALSE NEWS", te="తప్పుడు సమాచారం")], reveal=True)
B("drama", "వైజాగ్ కాంట్రాక్టర్లకి, మామూలు కంటే చాలా ఎక్కువ మాంసం, కూరగాయలు ఆర్డర్ ఇచ్చారు.", "Vizag contractorlaki, maamoolu kante chaalaa ekkuva maamsam, kooragaayalu order ichaaru.", 2, [
    S("crates of fresh vegetables and covered baskets stacked high on a handcart in a harbour-side market lane", "far more food than the town's ships need", "green gourds, onions, jute sacks, wet stone", "medium shot, 35 mm lens",
      setting="a wholesale market lane near the Visakhapatnam harbour in 1971", weather="humid early morning", light="soft grey morning light", people="two Indian porters seen from behind, faces not visible")])
B("rumour", "పెద్ద షిప్ వచ్చిందని బజార్‌లో పుకారు పుట్టాలి. అది గూఢచారుల చెవిలో పడాలి. అదీ ప్లాన్.", "Pedda ship vachindani bazaar lo pukaaru puttaali. Adi goodhachaarula chevilo padaali. Adee plan.", 2, [
    S("a small crowded tea stall in a harbour lane, glasses of tea on a wooden bench, heads leaning close together", "a rumour passes from ear to ear", "tea glasses, a kerosene stove, steam", "medium shot, 50 mm lens",
      setting="a tea stall in Visakhapatnam in 1971", weather="humid evening", light="one weak yellow bulb", people="Indian dock workers in lungis and cotton shirts seen from behind, faces not visible")])
B("telegram", "ఒక టెలిగ్రామ్ కూడా వెళ్ళింది. విక్రాంత్ నావికుడు, తన అమ్మ ఆరోగ్యం ఎలా ఉందని అడుగుతున్నట్టు.", "Oka telegram koodaa vellindi. Vikrant naavikudu, thana amma aarogyam elaa undani aduguthunnattu.", 2, [
    S("a brass telegraph key under a desk lamp, a blank folded paper slip beside it", "a private message goes out on the open air", "worn brass key, a blank paper slip, a pencil", "macro close-up, 100 mm lens", people="only the fingertips of one hand on the key")], reveal=True)
B("tele2", "చూడటానికి ఒక కొడుకు బాధ. నిజానికి అది, శత్రువు వినాలని వేసిన ఎర. మరి శత్రువు నమ్మాడా?", "Choodataaniki oka koduku baadha. Nijaaniki adi, shathruvu vinaalani vesina era. Mari shathruvu nammaadaa?", 2, [
    S("a radio listener's empty chair, a headset lying on an open blank logbook beside a receiver with glowing dials", "someone far away is listening", "headset, glowing dials, blank pages", "close shot, 50 mm lens", people="no people visible")])
B("bait", "మన నేవీ, ఒక పాత షిప్‌ని కూడా ఎరగా పంపింది. దాని పేరు ఐ ఎన్ ఎస్ రాజ్‌పుత్.", "Mana Navy, oka paatha ship ni koodaa eragaa pampindi. Daani peru I N S Rajput.", 2, [P(ROT)])
B("decoy", "దాని పని ఒక్కటే. విక్రాంత్ లా నటించాలి. శత్రువు కళ్ళు తన మీదే ఉండేలా చేయాలి.", "Daani pani okkate. Vikrant laa natinchaali. Shathruvu kallu thana meede undelaa cheyaali.", 2,
  scene=split("File:" + D2 + "#55", "THE HUNTER", "File:" + ROT + "#55", "THE BAIT"), search="File:" + ROT)
B("night_eye", "రాత్రి చీకట్లో, దూరం నుంచి, ఏ షిప్ ఏదో ఎవరు కనిపెట్టగలరు?", "Raathri cheekatlo, dooram nunchi, e ship edo evaru kanipettagalaru?", 2, [
    S("a dark ship's outline far away on a black sea, impossible to tell its size", "at night every ship looks the same", "a faint outline, black water", "long lens view, 135 mm lens", **SHIPN)])
B("danger", "అంటే, సబ్‌మెరైన్ టార్పిడోల ముందు రాజ్‌పుత్ కావాలనే నిలబడాలి. ఇది మామూలు విషయం కాదు.", "Ante, submarine torpedola mundu Rajput kaavaalane nilabadaali. Idi maamoolu vishayam kaadu.", 2, [
    S(DD + " alone on a dark sea, seen from far below the surface", "standing in front of the hunter", "a faint silhouette of the hull above, dark water", "low angle from under the water, 24 mm lens",
      label="BAIT", te="ఎర", **UNDER)])
B("port", "ఇక వైజాగ్. మన తూర్పు నేవీ కమాండ్‌కి కేంద్రం ఇదే.", "Ika Vizag. Mana thoorpu Navy command ki kendram ide.", 2, [F("visakhapatnam", 1, VIC + "#20")])
B("channel0", "పోర్ట్ లోపలికి, బయటికి వెళ్ళడానికి ఒకటే ఇరుకైన దారి. ఘాజీకి కావాల్సింది ఇదే.", "Port lopaliki, bayatiki velladaaniki okate irukaina daari. Ghazi ki kaavaalsindi ide.", 2, [
    S("a narrow harbour entrance between two dark rocky headlands, a breakwater and calm water inside", "only one way in and out", "rocks, surf line, a dark buoy", "high wide shot, 35 mm lens",
      label="ONE WAY OUT", te="ఒకటే దారి", **TOWN)])
B("worked", "మరి ప్లాన్ పని చేసిందా? ఘాజీ నిజంగా వైజాగ్ వైపు తిరిగిందా?", "Mari plan pani chesindaa? Ghazi nijamgaa Vizag vaipu thirigindaa?", 2, [P(D1 + "#30")])
B("yes", "తిరిగింది. విక్రాంత్ ఇక్కడే ఉందనుకుని, ఘాజీ వైజాగ్ దగ్గరే వెతకడం మొదలుపెట్టింది.", "Thirigindi. Vikrant ikkade undanukuni, Ghazi Vizag daggare vethakadam modalupettindi.", 2, [
    S("the thin dark tip of a periscope cutting the black sea surface near a dark coast", "searching for a ship that is not there", "a tiny wake, far-off dark hills", "low shot at water level, 85 mm lens", label="SEARCHING", te="వెతుకులాట", **NIGHTSEA)])
B("signal", "కరాచీ నుంచి ఘాజీకి వెళ్ళిన ఒక సిగ్నల్ తర్వాత దొరికింది. క్యారియర్ పోర్ట్‌లోనే ఉంది అని అందులో ఉంది.", "Karachi nunchi Ghazi ki vellina oka signal tharvaatha dorikindi. Carrier port lone undi ani andulo undi.", 2, [
    S("a crumpled water-stained blank paper slip drying on a steel tray under a lamp", "the message that came up from the wreck", "wrinkled wet paper with no writing, steel tray, water drops", "macro close-up, 100 mm lens", people="no people visible")])
B("dark", "ఊరంతా బ్లాక్‌అవుట్. ఇళ్ళ లైట్లే కాదు, సముద్రంలో దారి చూపే లైట్లు కూడా ఆపేశారు.", "Ooranthaa blackout. Illa lightle kaadu, samudramlo daari choope lightlu kooda aapeshaaru.", 2, [F("night city", 1, VIC + "#40")])
B("blind", "అంటే ఘాజీ కళ్ళు కట్టేసినట్టే. తను ఎక్కడ ఉందో, తనకే సరిగ్గా తెలియదు.", "Ante Ghazi kallu kattesinatte. Thanu ekkada undo, thanake sariggaa theliyadu.", 2, [
    S("a dark lighthouse on a rocky hill with its lamp switched off, black sea below", "the lights that show the way are dark", "cold glass lantern room, rocks, surf", "low angle, 35 mm lens", label="LIGHTS OFF", te="లైట్లు బంద్", **TOWN)])
B("lekka", "ఇక్కడే ఘాజీ లెక్క తప్పింది. వెతికే షిప్ ఇక్కడ లేదు, దారి చూపే లైట్ కూడా లేదు.", "Ikkade Ghazi lekka thappindi. Vethike ship ikkada ledu, daari choope light kooda ledu.", 2, [P(K[6])])
B("q2", "ఇప్పుడు ఆ రాత్రికి వెళదాం. డిసెంబర్ మూడు, నాలుగు తేదీల మధ్య రాత్రి.", "Ippudu aa raathriki veladaam. December moodu, naalugu thedeela madhya raathri.", 2, [
    S("a paper wall calendar page of December 1971 beside a dark window, a pencil circle on two days", "the night of the third and fourth", "thin paper, a nail, a pencil mark", "close shot, 50 mm lens",
      label="3/4 DECEMBER 1971", **HOME)])

# ================================================================ 3 that night
b.look(search="File:" + ROT, **SHIPN)
B("sail", "అర్ధరాత్రికి కొంచెం ముందు, ఐ ఎన్ ఎస్ రాజ్‌పుత్ పోర్ట్ నుంచి బయలుదేరింది.", "Ardharaathriki konchem mundu, I N S Rajput port nunchi bayaluderindi.", 3, [
    S(DD + " moving out of a dark harbour at night, no lights on board", "the bait goes out", "bow wave, dark breakwater, black water", "three-quarter view from the breakwater, 35 mm lens", label="RAJPUT SAILS",
      **clip("the dark destroyer moves slowly past the breakwater.", "a white bow wave curls along its side.", "the ship slides on into the black sea.", "slow pan with the ship",
             "steady slow movement, calm water", "low engine throb, water against the hull"))])
B("channel", "బయటికి వెళ్ళే దారి చాలా ఇరుకు. రెండు వైపులా చీకటి, కింద ఎంత లోతో తెలియని నీళ్ళు.", "Bayatiki velle daari chaalaa iruku. Rendu vaipulaa cheekati, kinda entha lotho theliyani neellu.", 3,
  scene=geomap([((83.30, 17.69), "VIZAG HARBOUR", 0.4), ((83.45, 17.66), "OPEN SEA", 2.0)], [((83.30, 17.69), (83.45, 17.66), 1.0)]), search="File:" + ROT)
B("fear", "ఆ చీకటిలో, వేటగాడు బయటే కాచుకుని ఉంటే ఏమవుతుంది?", "Aa cheekatilo, vetagaadu bayate kaachukuni unte emavuthundi?", 3, [
    S("black water off a harbour mouth at night, a faint shape just below the surface", "is the hunter waiting outside?", "faint swirl, a black buoy", "low shot at water level, 35 mm lens", **NIGHTSEA)])
B("clear", "ఒక పాత షిప్ ఇరుకు దారి దాటేసింది. ముందు నల్లటి సముద్రం, వెనక చీకటి వైజాగ్.", "Oka paatha ship iruku daari daatesindi. Mundu nallati samudram, venaka cheekati Vizag.", 3, [P(ROT + "#20")])
B("see", "అప్పుడే కెప్టెన్ కళ్ళకి ఏదో కనిపించింది. దాదాపు అర మైలు ముందు, నీళ్ళలో పెద్ద కలకలం.", "Appude captain kallaki edo kanipinchindi. Sumaaru ara mailu mundu, neellalo pedda kalakalam.", 3, [
    S("a patch of churning white water on a black sea at night, seen from a ship's bridge", "something is moving down there", "foam, a dark swirl, a ship's rail in the foreground", "wide shot from a ship's bridge, 50 mm lens",
      label="DISTURBANCE", te="నీళ్ళలో కలకలం", **NIGHTSEA,
      **clip("a patch of white water churns on the black sea.", "the swirl turns slowly and spreads.", "the foam settles and the water goes dark again.", "locked camera from the bridge",
             "churning water only, steady light", "rushing water, sea wind"))])
B("halfmile", "అర మైలు అంటే దాదాపు ఎనిమిది వందల మీటర్లు. ఆర్కే బీచ్ మీద పది నిమిషాల నడక.", "Ara mailu ante daadaapu enimidi vandala meetarlu. R K beach meeda padi nimishaala nadaka.", 3, [
    S("a long empty curved beach road along the sea at dusk with a row of lamp posts", "half a mile, a short walk", "lamp posts, a low sea wall, wet sand", "long lens view along the road, 85 mm lens",
      label="HALF A MILE", te="అర మైలు", setting="a long curved beach road of an Andhra city", weather="calm evening", light="soft dusk light", grade="natural colours, realistic photo", people="no people visible")])
B("dive", "కెప్టెన్ వెంటనే అనుకున్నారు... ఇది నీళ్ళలోకి దూకుతున్న సబ్‌మెరైన్!", "Captain ventane anukunnaaru... idi neellaloki dookuthunna submarine!", 3, [
    S(SUB + " tilting down steeply into dark water, bubbles streaming from its tower", "a submarine diving", "streams of bubbles, dark water, faint light from above", "side view, 35 mm lens", **UNDER)], reveal=True)
B("speed", "షిప్ పూర్తి స్పీడ్‌తో ఆ చోటికి దూసుకెళ్ళింది. ఆలోచించడానికి టైమ్ లేదు.", "Ship poorthi speed tho aa chotiki doosukellindi. Aalochinchadaaniki time ledu.", 3, [
    S(DD + " racing at full speed through a dark sea, a big white bow wave", "straight at the spot", "spray over the bow, black water", "low front three-quarter view, 28 mm lens", label="FULL SPEED")])
B("charges", "అక్కడ రెండు డెప్త్ ఛార్జులు వేశారు. ఒకటి, రెండు. అంతే.", "Akkada rendu depth charges veshaaru. Okati, rendu. Anthe.", 3, [
    S("two round steel drums rolling off the stern rail of an old warship into a dark sea", "two charges go in", "steel rails, white wake, splashes", "close shot at the stern, 35 mm lens", label="2 DEPTH CHARGES", te="రెండు ఛార్జులు")])
B("dc", "డెప్త్ ఛార్జ్ అంటే, నీళ్ళలో ఒక లోతుకి వెళ్ళి పేలే బాంబు డబ్బా. సబ్‌మెరైన్‌ని కుదిపేయడానికి.", "Depth charge ante, neellalo oka lothuki velli pele bomb dabbaa. Submarine ni kudipeyadaaniki.", 3, [
    S("one steel drum sinking slowly through dark green water, a thin trail of bubbles above it", "going down to the depth where it bursts", "bubbles, murky water", "side view, 50 mm lens", **UNDER)])
B("onward", "ఆ తర్వాత రాజ్‌పుత్ ఆగలేదు. తన పెద్ద మిషన్ కోసం ముందుకి వెళ్ళింది. మరి ఆ ఛార్జులు ఏమైనా తగిలాయా?", "Aa tharvaatha Rajput aagaledu. Thana pedda mission kosam munduki vellindi. Mari aa charges emainaa thagilaayaa?", 3, [P(ROT + "#35")])
b.look(search="File:" + VIC, **TOWN)
B("boom", "కొంచెంసేపటికి... సముద్రంలో ఒక పెద్ద పేలుడు. చీకట్లో నేల కూడా వణికినట్టు అనిపించింది.", "Konchemsepatiki... samudramlo oka pedda peludu. Cheekatlo nela kooda vanikinattu anipinchindi.", 3, [
    S("a dark sea at night under a low cloud that is lit faintly orange for a moment from below the horizon", "a huge blast far out at sea", "black water, a faint glow on the clouds", "wide shot from the shore, 28 mm lens", label="BOOM")], reveal=True)
B("battery", "తీరం మీద తుపాకులతో కాపలా ఉండే కోస్ట్ బ్యాటరీ సైనికులు అది విన్నారు. వెంటనే ఆపరేషన్స్ రూమ్‌కి రిపోర్ట్ చేశారు.", "Theeram meeda thupaakulatho kaapalaa unde coast battery sainikulu adi vinnaaru. Ventane operations room ki report cheshaaru.", 3, [
    S("an old concrete coastal gun post on a rocky cliff at night with a big gun barrel pointing to the sea", "the men on the cliff hear it first", "sandbags, a field telephone, rocks", "low wide shot, 28 mm lens",
      people="two Indian soldiers in 1971 uniforms seen from behind, faces not visible")])
B("time", "టైమ్ నోట్ చేశారు. సరిగ్గా అర్ధరాత్రి పన్నెండుంబావు.", "Time note cheshaaru. Sariggaa ardharaathri pannendumbaavu.", 3, [
    S("a logbook open on a steel desk beside a telephone, a hand holding a pen over it", "the time goes into the log", "ruled paper, a fountain pen, a desk lamp", "close shot from above, 50 mm lens", label="00:15 HOURS", te="పన్నెండుంబావు",
      **{**OPS, "people": "one adult hand only, no face"})])
B("minute", "ఆ నిమిషం గుర్తుపెట్టుకోండి. ఈ కథ మొత్తం ఆ ఒక్క నిమిషం చుట్టూనే తిరుగుతుంది.", "Aa nimisham gurthupettukondi. Ee katha mottham aa okka nimisham chuttoone thiruguthundi.", 3, [P(K[3] + "#10")])
B("city", "ఊహించండి, ఊళ్ళో వేల మంది కూడా ఆ శబ్దం విన్నారు. చాలా మంది భూకంపం అనుకుని బయటికి పరిగెత్తారు.", "Oohinchandi, oollo vela mandi kooda aa shabdam vinnaaru. Chaalaa mandi bhookampam anukuni bayatiki parigetthaaru.", 3, [
    S("an open front door of an old house at night with a kerosene lamp on the step and slippers left behind", "everyone ran out", "slippers, a lamp, an open door", "low close shot, 35 mm lens", **HOME)])
B("waiting", "ఆ రాత్రి అందరూ ప్రధానమంత్రి రేడియో ప్రసంగం కోసం ఎదురుచూస్తున్నారు. దేశమంతా టెన్షన్‌తో ఉన్న రాత్రి అది.", "Aa raathri andaroo pradhaanamanthri radio prasangam kosam edurucho osthunnaaru. Deshamanthaa tension tho unna raathri adi.".replace("o o", "oo"), 3, [
    F("radio", 1, K[8])])
b.look(search="File:" + K[9], **UNDER)
B("jacket", "తెల్లవారాక, నీళ్ళ మీద తేలుతున్న వస్తువుల్లో ఒక లైఫ్ జాకెట్ దొరికింది. దాని మీద పేరు... డయాబ్లో.", "Thellavaaraaka, neella meeda theluthunna vasthuvullo oka life jacket dorikindi. Daani meeda peru... Diablo.", 4, [
    S("an old faded canvas life jacket floating on grey-green sea water beside a small wooden fishing boat", "the sea gives back one clue", "wet canvas, loose straps, oil sheen on the water", "medium shot, 50 mm lens",
      setting="the sea off Visakhapatnam in 1971", weather="calm morning after a dark night", light="pale early morning light", people="only the dark hands of one fisherman reaching down")])
B("morning", "తర్వాత సముద్రం అడుగున ఉన్న ఆ శిథిలం నుంచి, కొన్ని వస్తువులు బయటికి తీశారు.", "Tharvaatha samudram aduguna unna aa shithilam nunchi, konni vasthuvulu bayatiki theeshaaru.", 3, [F("underwater", 1, K[9] + "#5")])
B("diver", "ఒక డైవర్ కిందికి వెళ్ళి, ఆ సబ్‌మెరైన్ గోడ మీద చెయ్యి పెట్టాడు. వేళ్ళకి అక్షరాలు తగిలాయి... ఘాజీ.", "Oka diver kindiki velli, aa submarine goda meeda cheyyi pettaadu. Vellaki aksharaalu thagilaayi... Ghazi.", 4, [
    S("the gloved hand of a diver resting on a dark riveted steel hull under water", "reading a name by touch", "rivets, silt, small bubbles, rough steel", "close shot, 35 mm lens",
      setting="the murky seabed off Visakhapatnam", weather="silty still water", light="dim green light from above", people="only one gloved hand and forearm")])
B("found", "కింద ఉన్నది ఘాజీనే. దాని ముందు భాగం చిరిగిపోయి ఉంది.", "Kinda unnadi Ghazi ne. Daani mundu bhaagam chirigipoyi undi.", 3, [
    S("the torn front end of a long dark submarine lying on a muddy seabed, twisted steel plates bent open", "the hunter lies broken", "silt, twisted plates, small fish", "low wide shot, 24 mm lens", label="THE WRECK", te="శిథిలం")])
B("clock2", "బయటికి తీసిన వాటిలో, ఆ గడియారం కూడా ఉంది. అది ఆగిన టైమ్... పన్నెండుంబావు.", "Bayatiki theesina vaatilo, aa gadiyaaram kooda undi. Adi aagina time... pannendumbaavu.", 3, [
    S("a small round brass clock with cracked glass lying on a wet canvas sheet on a wooden deck", "the clock comes up from the sea", "water drops, rust, a coil of rope", "close shot from above, 85 mm lens", label="12:15",
      setting="the wooden deck of a small Indian navy boat in 1971", weather="grey morning", light="flat grey daylight", grade="faded 1970s colour film", people="no people visible")], reveal=True)
B("same", "అంటే తీరం మీద పేలుడు విన్న క్షణమే, సబ్‌మెరైన్ లోపల టైమ్ ఆగిపోయింది.", "Ante theeram meeda peludu vinna kshaname, submarine lopala time aagipoyindi.", 3,
  scene=split("File:" + VIC + "#30", "BLAST HEARD: 00:15", "File:" + K[3] + "#20", "CLOCK STOPPED: 00:15"), search="File:" + VIC)
B("dead", "ఆ సబ్‌మెరైన్ లోపల మనుషులు ఉన్నారు. వాళ్ళు కూడా తమ దేశం మాట మీదే వచ్చారు.", "Aa submarine lopala manushulu unnaaru. Vaallu kooda thama desham maata meede vachaaru.", 3, [
    S("a calm sea at grey dawn with a single small ring of ripples on the water", "a quiet moment for the men below", "soft ripples, grey light", "wide calm shot, 50 mm lens", **NIGHTSEA)])
b.look(search="File:" + VIC, **OPS)
B("headline", "ఒక్క మాటలో నేవీ జవాబు ఇది. రాజ్‌పుత్ ఛార్జులే ఘాజీని ముంచాయి.", "Okka maatalo Navy javaabu idi. Rajput charges e Ghazi ni munchaayi.", 3, [
    S("an officer's hand pinning a small paper flag on a wall chart just off a harbour", "the official answer", "a pin, a sea chart, a pencil", "close shot, 50 mm lens", label="OFFICIAL VERSION", te="అధికారిక జవాబు",
      **{**OPS, "people": "one adult hand in a white sleeve only, no face"})])
B("history", "వైజాగ్ కార్పొరేషన్ చరిత్ర పేజీలో కూడా అదే రాసి ఉంది.", "Vizag corporation charithra pagelo kooda ade raasi undi.", 3, [P(VIC + "#45")])
B("hero", "ఒక పాత షిప్, ఒక పెద్ద వేటగాడిని ఓడించింది. కథ ఇక్కడ అయిపోవాలి కదా?", "Oka paatha ship, oka pedda vetagaadini odinchindi. Katha ikkada aipovaali kadaa?", 3, [F("ship sea", 1, ROT + "#10")])
B("but2", "కానీ ఇక్కడే కథ అడ్డం తిరిగింది. శిథిలం గురించి తెలిసిన కొన్ని విషయాలు, ఈ జవాబుకి సరిపోలేదు.", "Kaani ikkade katha addam thirigindi. Shithilam gurinchi thelisina konni vishayaalu, ee javaabuki saripoledu.", 3, [
    S("a long dark shape of a wreck on the seabed half hidden in silt, one question of light falling on its torn bow", "something does not fit", "silt, torn steel, drifting particles", "wide shot, 28 mm lens", label="DOESN'T FIT", te="సరిపోలేదు", **UNDER)])

# ================================================================ 4 what the wreck told
b.look(search="File:" + K[9], **UNDER)
B("clues", "శిథిలం మాట్లాడదు. కానీ దానికి మూడు గుర్తులు ఉన్నాయి.", "Shithilam maatlaadadu. Kaani daaniki moodu gurthulu unnaayi.", 4, [P(K[9])])
B("three", "రడ్డర్ ఏ వైపు తిరిగి ఉంది, డ్యామేజ్ ఎంత, చార్టుల మీద ఏం రాసి ఉంది.", "Rudder e vaipu thirigi undi, damage entha, chartula meeda em raasi undi.", 4,
  scene=check("WHAT THE WRECK SHOWED", ("THE RUDDER", True, 0.6), ("THE DAMAGE", True, 1.8), ("THE CHARTS", True, 3.0)), search="File:" + K[9])
B("rudder", "రడ్డర్ అంటే సబ్‌మెరైన్ తోక దగ్గర ఉండే స్టీరింగ్. దాన్ని ఎటు తిప్పితే, సబ్‌మెరైన్ అటు తిరుగుతుంది.", "Rudder ante submarine thoka daggara unde steering. Daanni etu thippithe, submarine atu thiruguthundi.", 4, [
    S("the tall flat rudder at the tail of an old submarine turned hard to one side, resting above a muddy seabed", "turned all the way to one side", "propeller blades, silt, rust", "low side view, 35 mm lens", label="RUDDER HARD OVER", te="పూర్తిగా ఒక పక్కకి")])
B("experts", "ఈ గుర్తులతో నేవీ నిపుణులు ఆ రాత్రిని మళ్ళీ కలిపి చూశారు.", "Ee gurthulatho Navy nipunulu aa raathrini mallee kalipi choosaaru.", 4, [
    S("a sea chart with pencil lines and small crosses under a desk lamp, brass dividers beside it", "putting the night back together", "pencil lines, crosses, an eraser", "top-down close shot, 50 mm lens", **OPS)])
B("up", "నేవీ నిపుణుల అంచనా ఇది. ఘాజీ తను ఎక్కడ ఉందో చూసుకోవడానికి పైకి వచ్చింది.", "Navy nipunula anchanaa idi. Ghazi thanu ekkada undo choosukovadaaniki paiki vachindi.", 4, [
    S("the thin tip of a periscope rising out of a black sea at night", "the hunter looks up", "a tiny white wake, black water", "low shot at water level, 85 mm lens", label="PERISCOPE", te="పెరిస్కోప్", **NIGHTSEA,
      **clip("the black sea lies flat and still.", "a thin periscope tip slowly rises out of the water.", "the periscope turns slightly, leaving a thin white wake.", "locked camera at water level",
             "slow small rise, gentle ripples", "soft lapping water"))])
B("periscope", "పెరిస్కోప్ అంటే, నీళ్ళ కింద నుంచి పైకి చూసే ఒక పొడవాటి కన్ను.", "Periscope ante, neella kinda nunchi paiki choose oka podavaati kannu.", 4, [P(K[8] + "#20")])
B("hard", "కానీ బ్లాక్‌అవుట్ వల్ల, బయట ఒక్క లైట్ కూడా కనిపించలేదు.", "Kaani blackout valla, bayata okka light kooda kanipinchaledu.", 4, [
    S("a completely dark coastline at night seen across black water, the outline of hills only faintly visible", "not one light to steer by", "black hills, black water", "wide shot, 50 mm lens", **NIGHTSEA)])
B("black", "పైన నల్లటి ఆకాశం, దూరంగా నల్లటి కొండలు. ఎటు చూసినా ఒకటే చీకటి.", "Paina nallati aakaasham, dooramgaa nallati kondalu. Etu choosinaa okate cheekati.", 4, [F("night sea", 1, D2 + "#40")])
B("saw", "అప్పుడే ఒక డిస్ట్రాయర్ తన వైపే దూసుకొస్తూ కనిపించి ఉండాలి.", "Appude oka destroyer thana vaipe doosukosthoo kanipinchi undaali.", 4, [
    S(DD + " coming head-on through the dark, a white bow wave, seen from water level", "a warship coming straight at it", "bow wave, dark hull", "low head-on view, 35 mm lens", label="HEAD-ON", **SHIPN)])
B("fright", "చీకట్లో ఒక యుద్ధ నౌక మీదకి దూసుకొస్తుంటే, ఎవరికైనా ముచ్చెమటలు పడతాయి.", "Cheekatlo oka yuddha nauka meedaki doosukosthunte, evarikainaa muchhematalu padathaayi.", 4, [P(K[1] + "#20")])
B("crash", "ఘాజీ కంగారుగా లోపలికి దూకింది. అదే టైమ్‌లో రడ్డర్ పూర్తిగా ఒక పక్కకి తిప్పింది.", "Ghazi kangaarugaa lopaliki dookindi. Ade time lo rudder poorthigaa oka pakkaki thippindi.", 4, [
    S(SUB + " diving steeply and turning hard to one side in dark water", "a desperate crash dive", "bubbles, a wake of silt, turning hull", "side view from below, 28 mm lens", label="CRASH DIVE", te="కంగారు డైవ్")])
B("seaward", "ఉద్దేశం ఒక్కటే. లోతైన సముద్రం వైపు పారిపోవాలి.", "Uddesham okkate. Lothaina samudram vaipu paaripovaali.", 4, [
    S("dark deep open sea seen from under the surface, the light fading into blue-black depth", "the deep water it wanted", "faint rays, empty water", "wide shot, 24 mm lens")])
B("shallow", "కానీ అక్కడ సముద్రం లోతు తక్కువ. ఆ కంగారులో, ముందు భాగం నేలకి గట్టిగా గుద్దుకుని ఉండొచ్చు.", "Kaani akkada samudram lothu thakkuva. Aa kangaarulo, mundu bhaagam nelaki gattigaa guddukuni undochu.", 4, [
    S("the bow of a dark submarine driven into a muddy seabed, a cloud of silt rising around it", "the nose hits the ground", "silt cloud, bent steel", "low close shot, 35 mm lens", label="NOSE HITS GROUND", te="నేలకి గుద్దుకుంది")])
B("fire", "ముందు భాగంలో మంటలు వచ్చి ఉంటాయని అంచనా. అక్కడే రెడీగా ఉన్నాయి మైన్స్, టార్పిడోలు.", "Mundu bhaagamlo mantalu vachi untaayani anchanaa. Akkade ready gaa unnaayi mines, torpedolu.", 4, [P(K[2] + "#20")], reveal=True)
B("chain", "ఒక మంట, రెడీగా ఉన్న మైన్స్... ఒక్క దెబ్బతో ముందు భాగం మొత్తం పేలిపోయింది.", "Oka manta, ready gaa unna mines... okka debbatho mundu bhaagam mottham pelipoyindi.", 4, [
    S("torn and bent steel plates of a submarine bow splayed open on the seabed", "the whole front is gone", "twisted plates, silt, small fish", "low wide shot, 24 mm lens")])
B("neat", "ఈ కథలో అన్నీ సరిపోతున్నాయి కదా? ఛార్జులు, భయంతో దూకడం, పేలుడు.", "Ee kathalo annee saripothunnaayi kadaa? Charges, bhayamtho dookadam, peludu.", 4, [P(D2 + "#30")])
B("close", "ఇంకో విషయం కూడా ఉంది. ఛార్జులు పడిన చోటు, శిథిలం దొరికిన చోటు, దాదాపు ఒకటే.", "Inko vishayam kooda undi. Charges padina chotu, shithilam dorikina chotu, daadaapu okate.", 4, [
    S("a small marker buoy floating on a calm grey sea above a dark shape on the seabed far below", "almost the same spot", "a rusty buoy, calm water", "high angle, 35 mm lens", label="SAME SPOT", te="అదే చోటు", **NIGHTSEA)])
B("prob", "అందుకే ఘాజీకి కొంతైనా దెబ్బ తగిలి ఉండే ఛాన్స్ చాలా ఎక్కువ అని రాశారు.", "Anduke Ghazi ki konthainaa debba thagili unde chance chaalaa ekkuva ani raashaaru.", 4, [P(D1 + "#45")])
b.look(search="File:" + VIC, **STUDY)
B("who_wrote", "ఈ మాటలు రాసింది వైస్ అడ్మిరల్ ఎన్ కృష్ణన్. ఆ యుద్ధం గురించి ఆయన ఒక పుస్తకం రాశారు.", "Ee maatalu raasindi Vice Admiral N Krishnan. Aa yuddham gurinchi aayana oka pusthakam raashaaru.", 4, [
    S("a closed old hardcover book with a plain dark blue cover on a wooden desk beside a window to the sea", "the book of the man who was there", "a pair of spectacles, an old pen", "close shot, 50 mm lens")])
B("book", "ఆ పుస్తకం పేరు, నో వే బట్ సరెండర్. ఆయన లెక్కలో, ఘాజీ మునగడానికి పెద్ద కారణం రాజ్‌పుత్.", "Aa pusthakam peru, No Way But Surrender. Aayana lekkalo, Ghazi munagadaaniki pedda kaaranam Rajput.", 4, [F("sea waves", 2, D1 + "#25")])
B("q3", "కానీ ఇదే కథని తర్వాత చదివిన వాళ్ళకి... ఏం కనిపించింది?", "Kaani ide kathani tharvaatha chadivina vaallaki... em kanipinchindi?", 4,
  scene=split("File:" + ROT + "#10", "THE NAVY: RAJPUT", "File:" + K[6] + "#25", "THE WRECK: ?"), search="File:" + ROT)

# ================================================================ 5 three doubts
b.look(search="File:" + VIC, **STUDY)
B("historian", "వాళ్ళలో ఒకరు వైస్ అడ్మిరల్ జి ఎం హీరానందాని. నేవీ అధికారిక చరిత్రకారుడు.", "Vaallalo okaru Vice Admiral G M Hiranandani. Navy adhikaarika charithrakaarudu.", 5, [
    S("a tall stack of old files tied with string beside a typewriter on a wooden desk", "the man who wrote the Navy's history", "string, yellowed paper, a typewriter", "medium close shot, 35 mm lens", label="OFFICIAL HISTORIAN", te="నేవీ చరిత్రకారుడు")])
B("tt", "ఆయన రాసిన నేవీ చరిత్ర పుస్తకం పేరు, ట్రాన్సిషన్ టు ట్రయంఫ్.", "Aayana raasina Navy charithra pusthakam peru, Transition to Triumph.", 5, [
    S("a thick closed hardcover book with a plain grey cover on a desk beside a window to the sea", "the Navy's own history", "a bookmark ribbon, soft dust", "close shot, 50 mm lens")])
B("doubt", "ఘాజీ కథని తర్వాత చదివిన చాలా మంది తల పట్టుకున్నారు. కొన్ని ప్రశ్నలు మిగిలిపోయాయి.", "Ghazi kathani tharvaatha chadivina chaalaa mandi thala pattukunnaaru. Konni prashnalu migilipoyaayi.", 5, [P(K[6] + "#10")])
B("d1", "మొదటి ప్రశ్న. పేలుడు నిజంగా ఏ రాత్రి జరిగింది?", "Modati prashna. Peludu nijamgaa e raathri jarigindi?", 5, [
    S("three paper calendar pages of early December pinned side by side on a wooden wall", "which night?", "pins, pencil marks, thin paper", "close shot, 50 mm lens", label="WHICH NIGHT?", te="ఏ రాత్రి?", **HOME)])
B("d1b", "కొందరు ఆఫీసర్ల జ్ఞాపకం ప్రకారం, అది ఒక రాత్రి ముందే జరిగింది.", "Kondaru officerla gnaapakam prakaaram, adi oka raathri munde jarigindi.", 5, [P(K[3] + "#35")])
B("d1c", "ఒక మాజీ నేవీ చీఫ్ అయితే, ఇంకా ముందు రాత్రి అని రాశారు.", "Oka maajee Navy chief aithe, inkaa mundu raathri ani raashaaru.", 5, [
    S("an old pen lying on a handwritten page with one date crossed out", "another night", "ink, a crossed-out line", "macro close-up, 100 mm lens", **STUDY)])
B("d1d", "అదే నిజమైతే, ఆ రాత్రి రాజ్‌పుత్ బయటికే వెళ్ళలేదు. మరి ఆ పేలుడుకి కారణం ఏంటి?", "Ade nijamaithe, aa raathri Rajput bayatike vellaledu. Mari aa peluduki kaaranam enti?", 5, [P(ROT + "#45")])
B("d2", "ఘాజీని ముంచిన ఆ పేలుడు, రాజ్‌పుత్ మీద ఉన్నవాళ్ళకి వినిపించిందా?", "Ghazi ni munchina aa peludu, Rajput meeda unnavaallaki vinipinchindaa?", 5, [
    S("the dark open bridge of an old warship at night, binoculars hanging by a strap, black sea beyond", "did the men on deck hear it?", "a compass, a voice pipe, binocular strap", "medium shot, 35 mm lens", label="DID THEY HEAR?", te="వినిపించిందా?", **SHIPN)])
B("d2b", "ఒక కథనం ప్రకారం, పేలుడు తర్వాత షిప్ గట్టిగా కుదిలింది.", "Oka kathanam prakaaram, peludu tharvaatha ship gattigaa kudilindi.", 5, [F("ship at sea", 2, ROT + "#30")])
B("d2c", "ఇంకో కథనం ప్రకారం, ఆ షిప్‌లో ఎవరూ ఆ పేలుడు విన్నట్టు కనిపించదు.", "Inko kathanam prakaaram, aa ship lo evaroo aa peludu vinnattu kanipinchadu.", 5, [
    S(DD + " sailing on calmly into the night, nothing happening around it", "as if nothing happened", "flat wake, dark water", "wide shot from behind, 50 mm lens", label="NOBODY HEARD IT?", te="ఎవరూ వినలేదా?", **SHIPN)], reveal=True)
B("d2d", "ఒకే షిప్, ఒకే రాత్రి. రెండు వేర్వేరు మాటలు. ఏది నిజం?", "Oke ship, oke raathri. Rendu ververe maatalu. Edi nijam?", 5, [P(D2 + "#45")])
b.look(search="File:" + K[9], **UNDER)
B("d3", "పాకిస్తాన్ సబ్‌మెరైన్ ఘాజీ శిథిలం, ఏ వైపుకి చిరిగింది? ఇదే అన్నిటికంటే పెద్ద ప్రశ్న.", "Pakistan submarine Ghazi shithilam, e vaipuki chirigindi? Ide annitikante pedda prashna.", 5, [
    S("the torn bow of a wrecked submarine on the seabed seen close, steel plates bent", "which way did the steel tear?", "bent plates, silt, a crab", "close low shot, 35 mm lens", label="WHICH WAY?", te="ఏ వైపుకి?")])
B("outside", "సాధారణంగా బయటి నుంచి బాంబు తగిలితే, గోడ లోపలికి వంగుతుంది.", "Saadhaaranamgaa bayati nunchi bomb thagilithe, goda lopaliki vanguthundi.", 5, [
    S("a steel plate dented inwards like a fist pressed into tin, lying on a seabed", "a blow from outside pushes in", "a deep inward dent, rust", "close shot, 50 mm lens")])
B("outward", "కానీ దిమ్మతిరిగే విషయం ఇది. ఘాజీ గోడ బయటికి చిరిగి ఉంది, లోపలి నుంచి ఏదో పేలినట్టు.", "Kaani dimmathirige vishayam idi. Ghazi goda bayatiki chirigi undi, lopali nunchi edo pelinattu.", 5, [
    S("torn steel hull plates peeled outwards from a submarine bow on the seabed", "blown from the inside", "plates bent outwards, silt", "low wide shot, 24 mm lens", label="BLOWN OUTWARDS", te="బయటికి చిరిగింది")], reveal=True)
B("tin", "ఒక టిన్ డబ్బాని లోపల నుంచి పేలిస్తే, దాని రేకులు బయటికి విచ్చుకుంటాయి. అచ్చం అలాగే.", "Oka tin dabbaani lopala nunchi pelisthe, daani rekulu bayatiki vichukuntaayi. Achham alaage.", 5, [
    S("an old tin can torn open from the inside, its metal petals curled outwards, lying on wet sand", "torn from the inside", "curled metal petals, wet sand", "macro close-up, 100 mm lens", setting="a wet sandy beach on the Andhra coast", weather="grey morning", light="soft grey light", grade="natural colours, realistic photo", people="no people visible")])
B("eggs", "ఇంకో వింత చూడండి. ముందు భాగం అంతా పేలిపోయినా, లోపల ఉన్న గుడ్లు మాత్రం ఒక్కటీ పగలలేదట!", "Inko vintha choodandi. Mundu bhaagam anthaa pelipoyinaa, lopala unna gudlu maathram okkatee pagalaledata!", 5, [
    S("a wire tray of whole white hen eggs on a steel galley shelf under water, fine silt drifting over them", "nothing in this tray is broken", "smooth whole shells, wire tray, drifting silt", "close shot, 50 mm lens",
      setting="the small galley of an old submarine under water", weather="still silty water", light="one diver's lamp from the side", people="no people visible")], reveal=True)
B("inner", "అంటే పేలుడు సబ్‌మెరైన్ లోపలే మొదలై ఉండొచ్చు. మరి నేవీ పెద్దలు ఏమన్నారు?", "Ante peludu submarine lopale modalai undochu. Mari Navy peddalu emannaaru?", 5, [P(K[8] + "#40")])
b.look(search="File:" + VIC, **STUDY)
B("chief", "ఆ మాజీ చీఫ్ అడ్మిరల్ అరుణ్ ప్రకాశ్. యుద్ధం జరిగిన నలభై ఏళ్ళ తర్వాత, ఒక సభలో ఆయన అన్న మాట ఇది.", "Aa maajee chief Admiral Arun Prakash. Yuddham jarigina nalabhai ella tharvaatha, oka sabhalo aayana anna maata idi.", 5, [
    S("an empty lectern with a microphone on a stage in a lecture hall, rows of empty chairs", "a former chief speaks", "microphone, wooden lectern, soft stage light", "wide shot, 35 mm lens",
      setting="a lecture hall in New Delhi", weather="still air indoors", light="warm stage light", grade="natural colours, realistic photo", people="no people visible")])
B("unknown", "ఘాజీ మునిగింది, తెలియని కారణాల వల్ల. ఇన్నాళ్ళూ రాజ్‌పుత్ కథ విన్నవాళ్ళకి, ఇది పెద్ద షాక్.", "Ghazi munigindi, theliyani kaaranaala valla. Innaalloo Rajput katha vinnavaallaki, idi pedda shock.", 5, [
    S("a dark sea at night with one small question of foam on its surface, nothing else", "nobody knows why", "black water, faint foam", "wide shot, 50 mm lens", label="UNKNOWN REASONS", te="తెలియని కారణాలు", **NIGHTSEA)], reveal=True)
B("later", "తర్వాత ఆయనే రాశారు. లోపల జరిగిన పేలుడు వల్లే ఘాజీ మునిగిందని.", "Tharvaatha aayane raashaaru. Lopala jarigina peludu valle Ghazi munigindani.", 5, [P(K[2] + "#40")])
B("papers", "మరి పాత రికార్డులు చూస్తే సరిపోదా? నైన్టీన్ ఎయిటీలో, ఒక నేవీ ఆఫీసర్ వెళ్ళి వెతికారు.", "Mari paatha recordulu choosthe saripodaa? Nineteen eighty lo, oka Navy officer velli vethikaaru.", 5, [
    S("long steel racks of old files in a dim record room, one rack completely empty", "the shelf that should hold the answer", "dusty files tied with cloth tape, an empty rack", "wide shot, 28 mm lens", setting="a naval record room in Visakhapatnam in 1980", people="one man in white uniform far away, seen from behind")])
B("gone", "ఘాజీ కాగితాలు, సిగ్నల్స్... అన్నీ ఆ ఏడాదే నాశనం చేసేశారని ఆయన రాశారు. ఇక మిగిలింది ప్రశ్నలే.", "Ghazi kaagithaalu, signals... Annee aa edaadhe naashanam chesesaarani aayana raashaaru. Ika migilindi prashnale.", 5, scene=check("GHAZI RECORDS, 1980", ("PAPERS", False, 0.6), ("SIGNALS", False, 1.4), ("ANSWERS", False, 3.2)), search="File:" + D2)

# ================================================================ 6 three answers
b.look(search="File:" + VIC, **UNDER)
B("answers", "ఘాజీని ఏది ముంచింది? మన ముందు మూడు జవాబులు ఉన్నాయి.", "Ghazi ni edi munchindi? Mana mundu moodu javaabulu unnaayi.", 6,
  scene=check("THREE ANSWERS", ("RAJPUT'S CHARGES", True, 0.6), ("ITS OWN MINE", True, 1.8), ("HYDROGEN GAS", True, 3.0)), search="File:" + D1)
B("a1", "ఒకటి, రాజ్‌పుత్ ఛార్జుల భయంతో కంగారుగా దూకి, నేలకి గుద్దుకుని, లోపల మంటలు.", "Okati, Rajput charges bhayamtho kangaarugaa dooki, nelaki guddukuni, lopala mantalu.", 6, [P(D1 + "#40")])
B("a2", "రెండు, తను మోసుకొచ్చిన మైన్స్‌లో ఒకటి పొరపాటున పేలిపోయింది.", "Rendu, thanu mosukochina mines lo okati porapaatuna pelipoyindi.", 6, [
    S("a row of round sea mines in steel racks inside a cramped submarine, one with a faint wisp of smoke", "its own cargo", "steel racks, bolts, a thin wisp", "close shot, 35 mm lens", label="ITS OWN MINE", te="తన మైనే", **SUBIN)])
B("pak", "పాకిస్తాన్ వైపు వినిపించే మాట ఇదే. తమ సబ్‌మెరైన్ తన మైన్స్ వల్లో, లోపలి పేలుడు వల్లో పోయిందని.", "Pakistan vaipu vinipinche maata ide. Thama submarine thana mines vallo, lopali peludu vallo poyindani.", 6, [P(K[1] + "#40")])
B("a3", "మూడు, బ్యాటరీల దగ్గర పోగైన హైడ్రోజన్ గ్యాస్ పేలింది.", "Moodu, batteryela daggara pogaina hydrogen gas pelindi.", 6, [
    S("a dark battery room of an old submarine with a faint haze hanging above the battery cells", "an invisible gas gathers", "copper cables, a haze, a warning lamp", "low wide shot, 28 mm lens", label="HYDROGEN GAS", te="హైడ్రోజన్", **SUBIN)])
B("h2", "గుర్తుందా ఆ బ్యాటరీలు? ఛార్జ్ అయ్యేటప్పుడు, వాటి నుంచి హైడ్రోజన్ పోగవుతుంది.", "Gurthundaa aa batteryelu? Charge ayyetappudu, vaati nunchi hydrogen pogavuthundi.", 6, [P(K[9] + "#30")])
B("h2b", "ఒక్క చిన్న నిప్పురవ్వ చాలు, ఆ గ్యాస్ బాంబులా పేలడానికి.", "Okka chinna nippuravva chaalu, aa gas bomb laa peladaaniki.", 6, [
    S("one tiny spark jumping between two copper cable ends in a dark steel room", "one spark is enough", "copper ends, dark steel", "macro close-up, 100 mm lens", label="ONE SPARK", **SUBIN)])
B("sure", "మరి ఏది నిజం? ఎవరూ తేల్చి చెప్పలేకపోయారు. కానీ ఒక్క విషయం మాత్రం పక్కా. ఏంటది?", "Mari edi nijam? Evaroo thelchi cheppalekapoyaaru. Kaani okka vishayam maathram pakkaa. Entadi?", 6, [F("sea waves", 4, D2 + "#10")])
B("never", "విక్రాంత్ కోసం అంత దూరం వచ్చిన ఘాజీ, విక్రాంత్ దాకా ఎప్పుడూ చేరలేదు.", "Vikrant kosam antha dooram vachina Ghazi, Vikrant daakaa eppudoo cheraledu.", 6, [
    S("a grey aircraft carrier sailing calmly in daylight far out at sea, a long white wake behind it", "the target sails on", "white wake, calm sea", "high wide shot, 35 mm lens", label="VIKRANT SAFE", te="విక్రాంత్ సేఫ్",
      setting="the open Bay of Bengal in daylight", weather="calm sea, high clouds", light="soft morning sun", grade="faded 1970s colour film", people="no people visible")], reveal=True)
B("torp", "ఘాజీ టార్పిడోల్లో ఒక్కటి కూడా విక్రాంత్ వైపు వెళ్ళలేదు.", "Ghazi torpedollo okkati kooda Vikrant vaipu vellaledu.", 6, [P(K[2] + "#30")])
B("net", "దాన్ని వైజాగ్ దాకా తీసుకొచ్చింది మన వల. తప్పుడు ఇన్ఫర్మేషన్‌తో వేసిన వల.", "Daanni Vizag daakaa theesukochindi mana vala. Thappudu information tho vesina vala.", 6, [P(VIC + "#15")])
B("after", "ఆ తర్వాత యుద్ధంలో, విక్రాంత్ విమానాలు శత్రువు పోర్టుల మీద గట్టి దెబ్బ కొట్టాయి.", "Aa tharvaatha yuddhamlo, Vikrant vimaanaalu shathruvu portula meeda gatti debba kottaayi.", 6, [
    S("two old propeller fighter planes lifting off the bow of a grey carrier at dawn", "the carrier goes to work", "spray, propellers blurred, deck lines", "low wide shot from the deck, 24 mm lens",
      setting="the deck of a 1960s carrier in the Bay of Bengal", weather="fresh sea wind", light="pale dawn light", grade="faded 1970s colour film", people="no people visible")])
b.look(search="File:" + K[9], **UNDER)
B("rest", "ఆ రాత్రి జవాబు మాత్రం, ఘాజీతో పాటే వైజాగ్ సముద్రం అడుగున ఉండిపోయింది.", "Aa raathri javaabu maathram, Ghazi tho paate Vizag samudram aduguna undipoyindi.", 6, [
    S("the long dark wreck of an old submarine resting on a muddy seabed in murky green water, small fish around it", "the answer stays down there", "silt, small fish, soft green light", "slow wide shot, 24 mm lens",
      **clip("the dark wreck rests on the muddy seabed.", "fine silt drifts slowly over the hull.", "a few small fish swim past and the water stays calm.", "very slow push in",
             "slow drifting silt, gentle fish movement", "deep quiet water", hero=True))])
B("walk", "వైజాగ్ బీచ్ రోడ్ మీద నడిచేటప్పుడు, ఒక్కసారి ఆ సముద్రం వైపు చూడండి.", "Vizag beach road meeda nadichetappudu, okkasaari aa samudram vaipu choodandi.", 6, [F("visakhapatnam beach", 1, VIC + "#60")])
B("ask", "మీరైతే ఏ జవాబు నమ్ముతారు? రాజ్‌పుత్ ఛార్జులా, తన మైనా, లేక హైడ్రోజనా? కామెంట్‌లో రాయండి.", "Meeraithe e javaabu nammuthaaru? Rajput charges aa, thana mine aa, leka hydrogen aa? Comment lo raayandi.", 6, [P(D2 + "#20")])
B("sub", "ప్రపంచం దాచిన ఇలాంటి నిజమైన కథల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.", "Prapancham daachina ilaanti nijamaina kathala kosam, subscribe chesukondi.", 6, [P(D1 + "#60")])

C = b.claim
claims = [
    C("The Pakistani submarine Ghazi was the former US submarine Diablo, about 2,500 tons, renamed.", "whose hunter diablo tons", "fact", [IITK, BR, UB],
      "the 2500 ton ex-US submarine Diablo, re-named PNS Ghazi, was fed mis-intelligence that INS Vikrant was at Vizag when it was actually at a secret cove."),
    C("Ghazi was sent a long distance to seek out the aircraft carrier INS Vikrant; The Wire gives a 3,000-mile voyage.", "why long mission vikrant far miles knew", "fact", [IITK, WI, BR],
      "the submarine PNS Ghazi which had been deployed long distance to seek out the Vikrant, was sunk on Dec 3 at Vishakhapatnam harbour."),
    C("Vikrant was hidden at a secret cove while Ghazi was fed false information that it was at Vizag.", "hide cove misinfo yes net", "fact", [IITK, BR, RD],
      "was fed mis-intelligence that INS Vikrant was at Vizag when it was actually at a secret cove."),
    C("Krishnan: much more rations, especially meat and fresh vegetables, were ordered at Visakhapatnam so that bazaar rumours would reach spies.", "drama rumour", "fact", [I1, IITK, BR],
      "we ordered much more rations, especially meat and fresh vegetables, from our contractors"),
    C("An unclassified private telegram, as if from a sailor of Vikrant, asked about his sick mother, to be overheard by the enemy.", "telegram tele2", "fact", [I1, IITK, BR],
      "asking about the welfare of his mother"),
    C("A signal from Karachi to Ghazi, recovered from the wreck, said the carrier was in port.", "signal", "fact", [I1, IITK, BR],
      "In a secret signal which we recovered from the sunken GHAZI"),
    C("Among the floating debris was a lifebelt with the old name Diablo.", "jacket", "fact", [SI, N1, I2],
      "Among the debris was a lifebelt with"),
    C("A diver put his hand on the ship's side and felt the letters of GHAZI.", "diver", "fact", [I2, I1, BR],
      "he had put his hand on the ships side and felt the letters of GHAZI"),
    C("The eggs inside the submarine were totally intact although the explosion had destroyed its forward end (told by Navy divers' officers).", "eggs", "disputed", [I2, I1, BR],
      "the eggs inside the submarine were totally intact"),
    C("In December 1980 a Navy officer wrote that all Ghazi papers and signals had been destroyed that year.", "papers gone", "fact", [TI, I2, BR],
      "all Gazi papers and signals were destroyed this year"),
    C("The destroyer INS Rajput acted as the decoy for Vikrant.", "bait decoy night_eye danger", "fact", [IITK, BR, N1], "The destroyer INS Rajput, was acting as decoy for the Vikrant."),
    C("The Eastern Naval Command has its base at Visakhapatnam (since 1947).", "port", "fact", [GV, BR, IP], "The Eastern Naval Command established its base in Visakhapatnam."),
    C("Rajput sailed before midnight of 3/4 December and went out along the narrow channel.", "q2 sail channel channel0 clear", "fact", [IITK, BR, IP],
      "The RAJPUT sailed before midnight of 3/4 December and, on clearing harbour, proceeded along the narrow channel."),
    C("Clear of the harbour, the commanding officer saw a severe disturbance in the water about half a mile ahead and took it for a diving submarine.", "see halfmile dive", "fact", [IITK, BR, N1],
      "Having got clear, the Commanding Officer saw what he thought was a severe disturbance in the water, about half a mile ahead."),
    C("He closed the spot at speed and dropped two depth charges, then went on with his main mission.", "speed charges onward", "fact", [IITK, BR, IP],
      "He closed the spot at speed and dropped at the position two charges."),
    C("A little later a very loud explosion was heard by the Coast Battery and reported to the Maritime Operations Room; the time was 0015 hours.", "boom battery time minute night", "fact", [IITK, BR, IP],
      "A little later, a very loud explosion was heard by the Coast Battery who reported the same to the Maritime Operations Room."),
    C("The clock recovered from the Ghazi had stopped at the same time as the explosion, 0015.", "clock clock2 same morning", "fact", [IITK, BR, IP],
      "The clock recovered from the GHAZI showed that it had stopped functioning at the same time."),
    C("Several thousand people waiting for the Prime Minister's broadcast heard the explosion and many came out thinking it was an earthquake.", "quake radio city waiting", "fact", [IITK, BR, IP],
      "Several thousand people waiting to hear the Prime Minister's broadcast to the nation also heard the explosion and many came out thinking that it was an earthquake."),
    C("There was a blackout and all navigational lights were switched off, which made it very hard for Ghazi to fix her position.", "dark blind hard black lekka", "fact", [IITK, BR],
      "an operation which was made extremely difficult by the blackout and the switching off of all navigational lights."),
    C("Naval experts judged the night from the position of Ghazi's rudder, the extent of the damage and notes on the recovered charts.", "three rudder experts", "fact", [IITK, BR],
      "From the position of the rudder of the GHAZI, the extent of damage she has suffered, and the notations on charts recovered, the situation has been assessed by naval experts as follows:"),
    C("Their assessment: Ghazi came up to periscope or surface depth to fix her position, probably saw or heard a destroyer coming almost head-on, dived in a hurry with the rudder hard over to get away to seaward.",
      "up saw fright crash seaward", "fact", [IITK, BR],
      "she obviously dived in a tremendous hurry and at the same time put her rudder hard over in order to get away to seaward."),
    C("In the crash dive her nose may have hit the shallow ground; a fire probably broke out forward where mines and torpedoes were, fully armed.", "shallow fire chain armed a1", "fact", [IITK, BR],
      "It is possible that in her desperate crash dive, her nose must have hit the shallow ground hard when she bottomed."),
    C("The charges were dropped so close to the wreck's position that some damage to Ghazi is a very high probability (Krishnan).", "close prob", "fact", [IITK, BR],
      "the position where the charges were dropped was so close to the position of the wreck of the GHAZI that some damage to the latter is a very high probability."),
    C("Vice Admiral N. Krishnan wrote the book No Way But Surrender and there names Rajput's charges as the prime reason.", "who_wrote book", "fact", [IITK, BR, IP],
      "Vice Admiral N Krishnan suggests that this was the prime reason for the sinking of the Ghazi"),
    C("The official answer credits INS Rajput with destroying the Ghazi off Visakhapatnam; the Visakhapatnam corporation's history says so.", "headline history hero", "disputed", [GV, IE, BR],
      "INS Rajput of the Indian Navy destroyed the Pakistani submarine Ghazi in the Indo-Pak War off the coast of Visakhapatnam"),
    C("Vice Admiral G.M. Hiranandani was the Navy's official historian and wrote Transition to Triumph.", "historian tt", "fact", [IITK, IP, N1], "In 1995, he was appointed the Official Historian of the Navy."),
    C("Other accounts say the blast came a night earlier; a former Navy chief wrote the night of 1/2 December.", "d1 d1b d1c d1d historian", "disputed", [IITK, BR, WI, IP],
      "such as that the Ghazi actually sank on 2nd night."),
    C("One account says Rajput got a heavy jolt from the blast; another says no one on Rajput appears to have heard it.", "d2 d2b d2c d2d", "disputed", [IITK, BR, N1],
      "However, no one on INS Rajput appears to have heard the explosion linked to the demise of the Ghazi."),
    C("The damage indicates an internal explosion: the hull was blown outwards.", "but2 found d3 outside outward tin inner", "disputed", [IITK, BR, WI],
      "Also the damage to the Ghazi indicate an internal explosion (hull blown outwards)."),
    C("In 2011 former Navy chief Arun Prakash said Ghazi sank for 'unknown reasons'; in 2021 he wrote it sank due to an internal explosion. The Navy has maintained Rajput sank it.", "chief unknown later", "disputed", [IE, WI, IITK],
      "Also the damage to the Ghazi indicate an internal explosion (hull blown outwards)."),
    C("It could have been a malfunction of one of the mines it carried, or a hydrogen explosion; Pakistani accounts blame its own mines or an internal explosion.", "answers a2 pak a3", "disputed", [IITK, N1, BR],
      "It could have been a malfunction of one of the many mines it was carrying, or a hydrogen explosion."),
    C("Hydrogen accumulates during charging and discharging of submarine batteries.", "batt h2 h2b", "fact", [IITK, BR], "Hydrogen normally accumulates during charging and discharging of submarine batteries."),
    C("Vikrant's later operations against ports and shipping were very effective; Ghazi never reached it.", "why_v after never torp", "fact", [IITK, WI, BR],
      "the sustained aircraft carrier (Vikrant) operations against ports and hostile shipping were very effective."),
]
K_ = b.keys
b.write("ghazi-vizag", {
    "topic": "PNS Ghazi: the Pakistani submarine that sank off Visakhapatnam in December 1971 while hunting INS Vikrant (the decoy INS Rajput, the clock at 00:15, three theories)",
    "category": "history", "focus": "secret",
    "pick_of": "2027-01-02:ghazi-vizag",
    "angle": "One night at Vizag: a trap of false information brings the hunter, the bait fires two charges, a clock stops at 12:15; the Navy's answer, the wreck's doubts, three possible answers",
    "title": "వైజాగ్ సముద్రం అడుగున పాకిస్తాన్ సబ్‌మెరైన్! | PNS Ghazi Vizag 1971 Story Telugu",
    "title_b": "12:15కి ఆగిన గడియారం... ఘాజీని ఎవరు ముంచారు? | Ghazi Submarine Mystery in Telugu",
    "search_te": "ఘాజీ సబ్‌మెరైన్ వైజాగ్, 1971 యుద్ధం కథ",
    "thumbnail_text": "వైజాగ్ సముద్రంలో|పాక్ సబ్‌మెరైన్?!",
    "thumbnail_visual": "the long dark wreck of an old submarine on a murky seabed, its bow torn open; one clear detail: a small brass clock among the plates",
    "thumbnail_badge": "నిజమైన కథ",
    "thumbnail_variants": [{"text": "12:15కి|గడియారం ఆగింది!", "visual": "a small brass clock with cracked glass on a wet steel wall inside a submarine, hands at a quarter past twelve"},
                           {"text": "ఒక పాత షిప్|ఎరగా వెళ్ళింది!", "visual": "an old grey two-funnel destroyer alone on a dark sea at night, all lights off"}],
    "thumbnail_design": {
        "subject": "realistic underwater photograph of the front half of an old dark grey 1940s submarine lying on a murky seabed, its bow steel plates torn open, fine silt in the water, "
                   "the whole bow inside the frame with space around it, ordinary dim green daylight from above, plain dark background",
        "subject_style": "photo",
        "scene": "realistic photograph of the Visakhapatnam coast at dusk, a calm grey-blue sea, green hills and a harbour breakwater on the left, natural muted colours, an empty calm sky on the right, deep focus",
        "big": [["PNS ", "white"], ["GHAZI", "yellow"]], "label": "వైజాగ్‌లో ఎలా మునిగింది?", "tag": "VISAKHAPATNAM  |  1971", "chips": [["00:15", "CLOCK STOPPED"], ["2", "DEPTH CHARGES"]],
        "photos": [{"search": "File:" + D2, "title_has": "Ussdiablo", "caption": "REAL: USS DIABLO"},
                   {"search": "File:" + VIC, "title_has": "Victory at sea monument", "caption": "REAL: VIZAG WAR MEMORIAL"}]},
    "description": [
        "వైజాగ్, అర్ధరాత్రి పన్నెండుంబావు. ఊరంతా భూకంపం అనుకుని బయటికి పరిగెత్తింది. సముద్రం అడుగున ఒక పాకిస్తాన్ సబ్‌మెరైన్ గడియారం అదే టైమ్‌కి ఆగిపోయింది. విక్రాంత్ కోసం వచ్చిన ఘాజీని, తప్పుడు సమాచారంతో వేసిన వల వైజాగ్ దాకా తీసుకొచ్చింది.",
        "నేవీ చెప్పిన జవాబు రాజ్‌పుత్ డెప్త్ ఛార్జులు. శిథిలం చెప్పిన కథ వేరే. ఏ రాత్రి జరిగింది, ఎవరికి వినిపించింది, గోడ ఏ వైపుకి చిరిగింది... మూడు జవాబులు, మీరే తేల్చండి.",
        "The true story of PNS Ghazi, the Pakistani submarine (formerly USS Diablo) that sank off Visakhapatnam in December 1971 while hunting the aircraft carrier INS Vikrant, told in Telugu. "
        "Vikrant was hidden at a secret cove, false information placed it at Vizag, and the old destroyer INS Rajput went out as the decoy and dropped two depth charges. At 00:15 a blast shook the city and "
        "the clock recovered from the wreck had stopped at the same time. The Navy credits Rajput; other accounts point to an internal explosion, its own mines or hydrogen from the batteries. "
        "Main sources: G.M. Hiranandani, Transition to Triumph (excerpts quoting N. Krishnan, No Way But Surrender); Greater Visakhapatnam Municipal Corporation; Bharat Rakshak; The Indian Express; The Wire (Adm. Arun Prakash)."],
    "tags": ["PNS Ghazi", "Ghazi submarine Telugu", "Vizag submarine", "INS Rajput", "INS Vikrant", "1971 war Telugu", "Visakhapatnam history", "Indian Navy Telugu", "Ghazi attack real story",
             "submarine mystery", "Indo Pak war 1971", "Vizag 1971", "Telugu documentary", "Telugu facts", "Indian Navy history"],
    "chapters": ["పన్నెండుంబావుకి పేలుడు", "వేటకు వచ్చిన సబ్‌మెరైన్", "మాటలతో వేసిన వల", "ఆ చీకటి రాత్రి", "శిథిలం చెప్పిన కథ", "మూడు ప్రశ్నలు", "మూడు జవాబులు"],
    "sources": [{"title": t, "url": u} for t, u in [
        ("G.M. Hiranandani, Transition to Triumph: History of the Indian Navy 1965-1975 (book excerpts, IIT Kanpur)", IITK), ("History of Visakhapatnam - Greater Visakhapatnam Municipal Corporation", GV),
        ("The Sinking of the Ghazi - Bharat Rakshak", BR), ("PNS Ghazi - Indpaedia (India Today and Hiranandani texts)", IP), ("Admiral S.M. Nanda interview - Rediff (2007)", RD),
        ("In 1971 war, Pak sub sunk for unknown reasons: ex-Navy chief - The Indian Express (2011)", IE), ("Adm. Arun Prakash on the Navy in 1971 - The Wire (2021)", WI),
        ("Pak submarine disaster in 1971 remains a mystery - The News (2016)", N1), ("USS Diablo (SS-479) - uboat.net", UB),
        ("1971 War: The Sinking of the Ghazi - Indian Defence Review (archived)", I1), ("Lt Gen J.F.R. Jacob on the sinking of Ghazi - Sify (2010, archived)", SI),
        ("Now, no record of Navy sinking Pakistani submarine in 1971 - The Times of India (2010, archived)", TI)]],
    "comment": "ఘాజీని ఏది ముంచింది అనుకుంటున్నారు? రాజ్‌పుత్ ఛార్జులా, తన మైనా, లేక హైడ్రోజనా?",
    "queue_order": ORDER, "claims": claims,
    "shorts": [
        {"from": K_["night"], "to": K_["why"], "title": "వైజాగ్‌లో అర్ధరాత్రి భూకంపం? కాదు! | PNS Ghazi Vizag Telugu", "comment": "ఆ రాత్రి మీ ఇంట్లో పెద్దవాళ్ళు ఎవరైనా ఆ శబ్దం విన్నారా?"},
        {"from": K_["bait"], "to": K_["worked"], "title": "ఎరగా వెళ్ళిన పాత షిప్! | INS Rajput Ghazi Telugu", "comment": "ఆ షిప్‌లో మీరుంటే భయపడేవాళ్లా?"},
        {"from": K_["clear"], "to": K_["onward"], "title": "అర మైలు ముందు నీళ్ళలో కలకలం! | Ghazi Sinking Night Telugu", "comment": "ఆ రెండు ఛార్జులే ఘాజీని ముంచాయా? మీ మాట రాయండి."},
        {"from": K_["d3"], "to": K_["inner"], "title": "బయటికి చిరిగిన సబ్‌మెరైన్! | Ghazi Wreck Mystery Telugu", "comment": "లోపలి పేలుడా, బయటి బాంబా? మీరేమనుకుంటున్నారు?"}],
    "more_shorts": [
        {"from": K_["misinfo"], "to": K_["tele2"], "title": "అమ్మకి బాగోలేదా? ఆ టెలిగ్రామ్ ఒక వల! | Ghazi Telegram Trap Telugu", "comment": "ఆ టెలిగ్రామ్ చూస్తే మీరైనా నమ్మేవాళ్ళా?"},
        {"from": K_["hunter"], "to": K_["mission"], "title": "అమెరికాలో పుట్టిన పాక్ సబ్‌మెరైన్! | Ghazi Diablo Telugu", "comment": "ఒక సబ్‌మెరైన్ పేరు ఎందుకు మార్చి ఉంటారు?"},
        {"from": K_["crash"], "to": K_["neat"], "title": "చీకట్లో కంగారు డైవ్! | Ghazi Last Minutes Telugu", "comment": "ఆ చీకట్లో ఆ సబ్‌మెరైన్ కెప్టెన్ ఏం చేసి ఉండాల్సింది?"},
        {"from": K_["doubt"], "to": K_["d1d"], "title": "పేలుడు ఏ రాత్రి జరిగింది? | Ghazi Mystery Telugu", "comment": "తేదీలు ఇలా మారడం మీకు వింతగా అనిపిస్తోందా?"},
        {"from": K_["answers"], "to": K_["sure"], "title": "ఘాజీని ముంచిన మూడు జవాబులు! | PNS Ghazi Telugu", "comment": "ఈ మూడింట్లో మీరు ఏది నమ్ముతారు?"}],
})
