"""Roopkund (Skeleton Lake) board builder. Run: python research/build_roopkund_board.py boards/<date>.json
Sources opened 2026-12-19: Nature Communications 10:3670 (Harney et al. 2019), MPI-SHH press release, National Geographic
(Romey 2019-08-20), Penn State news (2019-10-30), The Tribune (2009). Telugu is spoken-style for the Kiran TTS voice."""
import json, sys, re

# ---------- tiny Telugu -> Latin transliteration for the display-only narration_roman ----------
V = {'అ':'a','ఆ':'aa','ఇ':'i','ఈ':'ee','ఉ':'u','ఊ':'oo','ఋ':'ru','ఎ':'e','ఏ':'ee','ఐ':'ai','ఒ':'o','ఓ':'oo','ఔ':'au'}
M = {'ా':'aa','ి':'i','ీ':'ee','ు':'u','ూ':'oo','ృ':'ru','ె':'e','ే':'ee','ై':'ai','ొ':'o','ో':'oo','ౌ':'au'}
C = {'క':'k','ఖ':'kh','గ':'g','ఘ':'gh','ఙ':'ng','చ':'ch','ఛ':'chh','జ':'j','ఝ':'jh','ఞ':'ny','ట':'t','ఠ':'th','డ':'d','ఢ':'dh',
     'ణ':'n','త':'th','థ':'th','ద':'d','ధ':'dh','న':'n','ప':'p','ఫ':'ph','బ':'b','భ':'bh','మ':'m','య':'y','ర':'r','ల':'l',
     'వ':'v','శ':'sh','ష':'sh','స':'s','హ':'h','ళ':'l','ఱ':'r'}
def roman(t):
    out=[];i=0;n=len(t)
    while i<n:
        ch=t[i]
        if ch in C:
            base=C[ch];i+=1
            if i<n and t[i]=='్':
                out.append(base);i+=1
            elif i<n and t[i] in M:
                out.append(base+M[t[i]]);i+=1
            else:
                out.append(base+'a')
            if i<n and t[i] in 'ంః':
                out.append('m' if t[i]=='ం' else 'h');i+=1
        elif ch in V: out.append(V[ch]);i+=1
        elif ch=='ం': out.append('m');i+=1
        elif ch=='ః': out.append('h');i+=1
        elif ch in '\u200c\u200d': i+=1
        else: out.append(ch);i+=1
    s=''.join(out)
    s=re.sub(r'(?<=\w)a(?=[ .,?!…]|$)','a',s)
    return s[:1].upper()+s[1:]

AVOID="cars, phones, plastic, English text, modern clothing, gore, visible flesh, graphic injuries, cartoon style, Chinese or Japanese style"
KIT={
 'lake':("Roopkund Lake: a tiny round glacial lake about 40 m wide at 5,000 m in the Garhwal Himalaya, Uttarakhand, grey scree slopes, patches of old snow, black rock and the pyramid of Trishul peak behind","no people visible"),
 'bones':("the rocky shore of the high Himalayan Roopkund lake with weathered ancient bones and a skull lying scattered among grey stones and ice, respectful documentary look, no flesh","no people visible"),
 'pilgrim':("a stony Himalayan bugyal trail in Chamoli, Garhwal, with stone cairns, barren scree and high snow ridges","Garhwali pilgrims of the 9th century: men in coarse woollen dhotis, kurtas and shawls with turbans, women in sarees with woollen shawls, carrying cloth bundles and cane staffs, weathered faces"),
 'royal':("a ceremonial procession climbing a Himalayan mountain path in the 9th century: drummers, dancers in bright skirts, a king in a silk dhoti and simple gold crown, a queen in a red saree, attendants with parasols, steep green and grey slopes","a king in his 40s, a queen, dancers, drummers and attendants in early medieval North Indian clothing, jewellery, flower garlands"),
 'hail':("the Himalayan lake shore and mountain path under a sudden violent storm, enormous hailstones the size of cricket balls smashing onto rocks and water, dark clouds","a small group of pilgrims in woollen shawls sheltering with their arms over their heads, seen from a distance"),
 'lab':("a modern ancient-DNA clean room in Hyderabad, India: stainless benches, a sterile drill, labelled tubes, UV lamps, purple-blue light","two Indian scientists in white full-body cleanroom suits, hoods, masks and gloves"),
 'ams':("a university radiocarbon laboratory hall in Pennsylvania with an accelerator mass spectrometer, steel beamlines, cables, monitors","a laboratory scientist in a lab coat and glasses, seen from behind"),
 'crete':("the Greek island of Crete: whitewashed stone village, olive groves, rocky hills, deep blue Mediterranean sea","no people visible"),
 'travel':("a dusty inland eastern Mediterranean road around the year 1800, olive trees, stone bridge, a mule caravan under the Ottoman empire","a small group of men and women travellers in wool coats, headscarves and brimmed hats, leading mules, faces turned away"),
 'map':("an old hand-drawn parchment map of the Himalaya and the Mediterranean on a dark wooden table, brass compass, candle","no people visible"),
 'double':("two layers of bones in the ice of a Himalayan lake, an older layer deep below and a newer one on top, a cutaway documentary visual","no people visible"),
 'trek':("a rocky Himalayan trail near Roopkund with a few modern trekkers' tents far below, mountains at sunrise","no people visible"),
}
LIGHT={'dawn':"cold blue pre-dawn light with a pink glow on the peaks",'day':"hard clear high-altitude sunlight, deep blue sky",'storm':"dark dramatic storm light, flashes of lightning",
 'lab':"cool clinical light with violet accents",'gold':"warm golden-hour light",'night':"moonlit blue night with stars"}

def still(kit,subject,moment,light='day',camera="wide cinematic shot, 28 mm lens",grade="cold blue-grey with warm highlights, documentary realism",weather="thin cold air, drifting mist",details=None):
    st,pe=KIT[kit]
    if len(moment)<10: moment=moment+" in the scene"
    return {"subject":subject,"moment":moment,"people":pe,"setting":st,"weather":weather,"light":LIGHT[light],"camera":camera,"grade":grade,
            "details":details or "rough textures of stone, ice crystals, weathered bone, fine mist, believable scale","avoid":AVOID}

BEATS=[]; CH=0
def ch(i): 
    global CH; CH=i
def add(text,**k):
    b={"narration":text,"narration_roman":roman(text),"chapter":CH,"search":k.pop('search',"Roopkund lake"),"visual_type":"ai_image"}
    b.update(k); BEATS.append(b); return b
def ai(kit,subject,moment,light="day",motion="zoom_in",label=None,camera=None,**kw):
    s={"still":still(kit,subject,moment,light,**({'camera':camera} if camera else {})),"motion":motion}
    if label: s["label"]=label
    s.update(kw); return s
def photo(q,motion="pan_left",pick=1): return {"search":q,"pick":pick,"motion":motion}
def clip(s,t0,t1,t2,camera,physics,sound,frm="text",hero=False):
    s["clip"]={"t0":t0,"t1":t1,"t2":t2,"camera":camera,"physics":physics,"sound":sound}; s["clip_from"]=frm
    if hero: s["hero"]=True
    return s
def B(text,shots,visual,**k):
    if len(visual)<10: visual=visual+" visual"
    return add(text,shots=shots,visual=visual,**k)
def X(text,kit,subject,moment,q,light="day",motion="zoom_in",**k):
    return B(text,[ai(kit,subject,moment,light,motion=motion),photo(q,"pan_left" if motion!="pan_left" else "pan_right")],moment,**k)
def D(text,title,source,headline,paras,hl,**k):
    return add(text,visual="document graphic",scene={"type":"document","fact":{"title":title,"source":source,"headline":headline,"paragraphs":paras,"highlight":hl}},**k)
def MAP(text,pins,routes,focus,**k):
    return add(text,visual="map graphic",scene={"type":"map","map":{"pins":pins,"routes":routes,"focus":focus}},**k)
def CL(text,title,items,**k):
    return add(text,visual="checklist graphic",scene={"type":"checklist","checklist":{"title":title,"items":[{"text":a,"ok":ok,"at":t} for a,ok,t in items]}},**k)
def SP(text,l,r,**k):
    return add(text,visual="split graphic",scene={"type":"split","split":{"left":{"search":l[0],"label":l[1]},"right":{"search":r[0],"label":r[1]}}},**k)

NAT="Harney et al., Nature Communications 10:3670 (2019)"
# ================= CHAPTER 0: HOOK =================
ch(0)
B("హిమాలయాల్లో ఒక సరస్సు ఉంది... మంచు కరిగితే, దాని ఒడ్డున మనుషుల అస్థిపంజరాలు కనిపిస్తాయి!",
  [clip(ai('lake',"snow melting off the shore of a small dark Himalayan lake, revealing weathered human skeletons and skulls on the stones","the snow slides away and the bones appear","dawn",camera="low wide shot at the water line"),
     "a smooth blanket of snow covers the shore of a dark round lake under blue dawn light.","the snow slumps and slides away in a thin avalanche, uncovering a scatter of pale bones and skulls on the grey stones.","the camera settles on a lone skull beside the black water; breath-like mist drifts.","slow push in, slight tilt down","snow sliding realistically, mist drifting, no people","deep wind, a distant crack of ice",hero=True)],
  "snow slides off the lake shore to reveal old bones",label="అస్థిపంజరాల సరస్సు")
D("ఇది కట్టుకథ కాదు... సైంటిస్టులు రాసిన మాటే ఇది, చూడండి.","Ancient DNA from the skeletons of Roopkund Lake",NAT,"SEVERAL HUNDRED",
  ["Situated at over 5,000 meters above sea level in the Himalayan Mountains, Roopkund Lake is home to the scattered skeletal remains of several hundred individuals of unknown origin."],
  ["scattered skeletal remains of several hundred individuals of unknown origin"],callout="5,000+ మీ",callout_sub="ఎత్తు")
B("ఐదు వేల మీటర్ల పైన... ఊరు లేదు, చెట్టు లేదు, ఎటు చూసినా మంచు కొండలే.",
  [ai('lake',"a tiny round lake ringed by grey scree and snow with giant Himalayan peaks behind","utter loneliness at five thousand metres","dawn",label="5,000 మీ+"),photo("Trishul peak Himalaya")],"remote lake among peaks")
X("ఇక్కడికి చేరాలంటే రోజుల తరబడి కొండలు ఎక్కాలి... ట్రెక్కింగ్ చేసేవాళ్ళు, స్థానిక యాత్రికులు మాత్రమే వస్తుంటారు.","trek","a few small tents and a winding trail far below a vast snowy ridge","the long climb","Himalaya trekking trail",motion="pan_right")
CL("అందుకే దీన్ని అస్థిపంజరాల సరస్సు అనీ, మిస్టరీ లేక్ అనీ పిలుస్తారు.","ఈ సరస్సు పేర్లు",[("స్కెలిటన్ లేక్",True,0.8),("మిస్టరీ లేక్",True,2.4)])
X("ఈ సరస్సు వెడల్పు కేవలం నలభై మీటర్లే... అంత చిన్న చెరువులో ఇంత పెద్ద రహస్యం!","lake","a tiny round pond-like lake dwarfed by huge peaks","a small lake, a huge secret","small mountain lake",light="dawn",motion="zoom_out",callout="40 మీటర్లు",callout_sub="వెడల్పు")
B("ఇక్కడ ఎనిమిది వందల మంది వరకూ చనిపోయారని చెబుతారు... అదీ అందరూ ఒకేసారి!",
  [ai('bones',"an ocean of old bones and skulls scattered along a frozen shoreline","hundreds of remains stretching away","day",motion="pan_right"),photo("Roopkund lake skeletons","zoom_in")],"hundreds of bones",reveal=True,callout="800?",callout_sub="అంచనా")
B("కానీ ఇరవై ఒకటో శతాబ్దపు డీఎన్ఏ పరీక్ష... ఆ కథనే తలకిందులు చేసింది!",
  [ai('lab',"a DNA sequencing machine screen glowing in a dark clean lab with a bone sample tube in focus","the result appears on screen","lab",label="డీఎన్ఏ")],"dna lab")
B("ఎందుకంటే ఆ అస్థిపంజరాల్లో... అందరూ భారతీయులు కాదు!",
  [ai('bones',"a single weathered skull in the foreground on grey stones, blue ice behind","the unexpected answer","dawn",camera="macro low angle, 50 mm lens"),photo("Himalaya glacier lake","pan_right")],"skull close-up",reveal=True)
B("కొందరివి గ్రీసు, క్రీట్ దీవి ప్రజల జన్యువులకు దగ్గరగా ఉన్నాయి... ఇక్కడ, హిమాలయాల్లో!",
  [ai('crete',"white stone houses and olive trees above a blue Aegean-style sea on Crete","a world away from the Himalaya","day",motion="pan_left"),photo("Crete Greece village")],"Crete village")
B("వాళ్ళు ఇక్కడికి ఎలా వచ్చారు? ఎప్పుడు చనిపోయారు? ఎలా చనిపోయారు?",
  [ai('lake',"a lone figure-less lake under heavy cloud, bones faintly visible at the edge","three unanswered questions","dawn",motion="zoom_out"),photo("Nanda Devi mountain","zoom_out")],"questions over the lake")
B("ఈ వీడియో చివర్లో... సైంటిస్టులకే సమాధానం తెలియని ఒక ప్రశ్న చెబుతాను.",
  [ai('map',"an old parchment map with a single red circle high in the Himalaya","a promise of a final riddle","gold"),photo("Garhwal Himalaya","zoom_in")],"map riddle")
MAP("ఇది మన దేశంలోనే... ఉత్తరాఖండ్ రాష్ట్రంలో, చమోలి జిల్లా కొండల్లో.",
  [{"lonlat":[78.4867,17.385],"label":"హైదరాబాద్","at":0.4},{"lonlat":[79.7317,30.2622],"label":"రూప్‌కుండ్","at":2.0}],
  [{"from":[78.4867,17.385],"to":[79.7317,30.2622],"at":1.0,"color":"#38BDF8","dashed":True}],[[76.5,15.5],[82.0,32.0]])
B("ఏడాదిలో చాలా నెలలు సరస్సు గడ్డకట్టే ఉంటుంది... నీరు కనిపించేది కొన్ని వారాలే.",
  [photo("Himalaya frozen lake","pan_left"),ai('lake',"a frozen white lake with only a dark patch of water open at one edge","the thaw begins","day",motion="zoom_out")],"frozen lake")
B("ఇప్పుడు కథను మొదటి నుంచి చూద్దాం... ఒక పాత జానపద పాటతో మొదలుపెడదాం.",
  [ai('pilgrim',"pilgrims silhouetted on a high ridge at dawn walking in a line","the old story begins","dawn",motion="pan_right"),photo("Nanda Devi")],"pilgrims on ridge")
# ================= CHAPTER 1: LEGEND & OLD THEORIES =================
ch(1)
B("ఆ ప్రాంతంలో ఒక పాత కథ చెబుతారు... నందాదేవి అనే పర్వత దేవత కథ.",
  [ai('lake',"the twin-peaked Himalayan mountain of Nanda Devi glowing pink at sunrise above the clouds","the mountain goddess's home","dawn",label="నందాదేవి"),photo("Nanda Devi peak","zoom_out")],"Nanda Devi sunrise")
X("ఈ కథ తరతరాలుగా కొండ ప్రజల నోళ్ళలో ఒక జానపద పాటగా నిలిచిపోయింది.","pilgrim","an old Garhwali singer with a hand drum singing to villagers by a fire","a song passed down","Garhwal folk singer",light="gold")
B("ఆ గుడికి ఒక రాజు, రాణి తమ పరివారంతో యాత్ర చేశారని అంటారు.",
  [ai('royal',"a royal procession winding up a Himalayan path with parasols and drums","the king and queen set out","gold",motion="pan_right"),photo("Garhwal temple Uttarakhand")],"royal procession")
B("దారిలో వాళ్ళు ఆటపాటలతో గోల చేసి... ఆ పవిత్ర కొండను అపవిత్రం చేశారని కథ!",
  [ai('royal',"dancers whirling and drummers playing on a sacred mountain meadow while peaks loom in silence","the celebration that angers the goddess","gold",motion="zoom_in"),photo("Garhwal folk dance","pan_left")],"dancing on holy ground")
B("అప్పుడు కోపంతో నందాదేవి... ఆకాశం నుంచి ఇనుప గుండ్లు విసిరిందని ఒక పాట అంటుంది!",
  [ai('hail',"black thunderclouds above a Himalayan ridge with streaks of falling ice like iron balls","the goddess's wrath","storm",motion="zoom_out",label="ఇనుప గుండ్లు")],"storm wrath",reveal=True,callout="కథ",callout_sub="జానపద పాట")
X("ఆ పాటలో రాజ్ జాత్ యాత్రలో నాట్యగత్తెలు కూడా ఉన్నారని వస్తుందట... ఆ ఆట పవిత్ర స్థలాన్ని అపవిత్రం చేసిందని కథ.","royal","dancers in bright skirts on a sacred meadow as storm clouds gather","dance before the storm","traditional dance Uttarakhand",light="storm")
B("అంటే పెద్ద పెద్ద వడగండ్ల వాన... ఇనుప గుండ్లలా కురిసిందా?",
  [clip(ai('hail',"giant hailstones the size of cricket balls pounding the stones and the dark lake","the hail smashes down","storm",camera="wide low shot, 24 mm lens"),
     "dark clouds boil over the lake and a few white stones of ice begin to fall.","a violent curtain of huge hailstones slams into the rocks, bouncing and shattering, the lake surface boils.","the hail eases; white ice lies heaped on the dark stones as steam drifts.","slow push in, slight handheld shake","ice stones bounce and shatter realistically, water splashes, no people","roaring hail on rock, thunder",frm="text",hero=True)],
  "hailstorm at the lake",reveal=True)
D("సైన్స్ పేపర్‌లో కూడా ఈ జానపద కథ నమోదైంది... చూడండి.","Ancient DNA from the skeletons of Roopkund Lake",NAT,"THE FOLKLORE",
  ["Local folklore describes a pilgrimage to the nearby shrine of the mountain goddess, Nanda Devi, undertaken by a king and queen and their many attendants, who—due to their inappropriate, celebratory behavior—were struck down by the wrath of Nanda Devi."],
  ["struck down by the wrath of Nanda Devi"])
B("ఈ ప్రాంతంలో ప్రతి పన్నెండేళ్ళకు ఒకసారి నందాదేవి రాజ్ జాత్ యాత్ర జరుగుతుంది.",
  [photo("Nanda Devi Raj Jat yatra","pan_right"),ai('pilgrim',"a long line of pilgrims with banners and shawls crossing a high meadow","the twelve-year pilgrimage","gold",motion="pan_left",label="12 ఏళ్ళకోసారి")],"Raj Jat pilgrimage",callout="12 ఏళ్ళు",callout_sub="రాజ్ జాత్")
B("ఆ యాత్ర దారి ఈ రూప్‌కుండ్ సరస్సు దగ్గర నుంచే వెళ్తుంది.",
  [ai('trail',"a mountain trail passing a small lake","the route skirts the lake","dawn") if False else ai('pilgrim',"a narrow trail beside a small dark lake with cairns","the pilgrim path passes the lake","dawn",motion="pan_right"),photo("Garhwal Himalaya trek")],"trail beside the lake")
B("అందుకే యాత్రికులు వడగండ్లలో చిక్కుకున్నారన్న ఊహ... చాలా కాలంగా ఉంది.",
  [ai('hail',"pilgrims crouching under shawls as ice falls around them on a mountain slope","caught in the open","storm",motion="zoom_in"),photo("hailstorm mountain","pan_left")],"pilgrims in hail")
B("ఇంకో ఊహ... ఇది ఒక సైన్యం, లేదా వ్యాపారుల బృందం తుఫానులో చిక్కుకుందని.",
  [ai('pilgrim',"a column of travellers with pack animals struggling through a blizzard on a high pass","an army or traders in a storm","storm",motion="pan_right"),photo("Himalaya blizzard","zoom_in")],"caravan in blizzard")
B("మూడో ఊహ... ఏదో అంటువ్యాధి వచ్చి, అందరూ చనిపోయారని.",
  [ai('pilgrim',"an empty abandoned camp at the edge of a lake with tents flapping in the wind","a silent camp","dawn",motion="zoom_out"),photo("Himalayan camp","pan_left")],"empty camp")
D("అందరి నమ్మకం ఒకటే... ఒకే భయంకర సంఘటనలో అందరూ చనిపోయారని.","The Secrets of Skeleton Lake","Penn State University news, 30 Oct 2019","ONE EVENT?",
  ["The prevailing modern theory was that the remains belong to one group of people, perhaps traveling together from the same geographical area, who died about 200-300 years ago.","It was proposed that all of these people were killed by a single catastrophic event, perhaps a rockslide, or maybe a deadly epidemic."],
  ["killed by a single catastrophic event"])
X("ఈ ఎముకలు ఎంత పాతవి అన్నదానిపై కూడా గందరగోళమే... కొందరు రెండు వందల ఏళ్ళన్నారు, కొందరు ఎనిమిది వందల సంవత్సరం అన్నారు.","bones","two handwritten date labels contradicting each other beside a bone","no agreement on the age","old handwritten notes",light="dawn",motion="zoom_in")
B("పైగా ఆ స్థలం బాగా చెదిరిపోయింది... రాళ్ళు జారి పడుతూ ఉంటాయి.",
  [ai('bones',"a rockslide of grey stones tumbling down a steep slope beside the lake","rocks burying and moving bones","day",motion="pan_left"),photo("rockslide Himalaya")],"rockslide")
X("రెండు వేల ప్రాంతంలోనే మొదటి డీఎన్ఏ పరీక్షలు జరిగాయి... అవి కేవలం భారతీయ లక్షణాలే అన్నాయి.","lab","a vintage DNA gel photo glowing on a lab bench in the 2000s","an early test, an early answer","DNA gel electrophoresis",light="lab")
B("ట్రెక్కింగ్ చేసేవాళ్ళు ఎముకలను ముట్టుకున్నారు, కొందరు తీసుకుపోయారు కూడా.",
  [ai('trek',"modern trekkers' tents and a single hand reaching toward a bone on the stones","bones disturbed by visitors","dawn",label="చెదిరిన స్థలం"),photo("Himalaya trekking","pan_right")],"trekkers disturbing the site")
X("అందుకే ఏ కథనూ గుడ్డిగా నమ్మకుండా... శాస్త్రవేత్తలు ఆధారాలు వెతకడం మొదలుపెట్టారు.","lab","a scientist's hands holding a magnifying glass over a map and a bone","looking for evidence","detective magnifying glass map",light="gold",motion="pan_right")
B("అందుకే ఈ ఎముకలపై ఇన్నేళ్ళు సరైన పరిశోధనే జరగలేదు.",
  [ai('bones',"a lone bone and a rusted old marker stone beside the lake","a mystery left alone","dawn",motion="zoom_out"),photo("Roopkund","pan_right",2)],"neglected site")
X("ఈ ఎముకల కొన్ని నమూనాలు ఆంత్రోపాలజికల్ సర్వే ఆఫ్ ఇండియా దగ్గర భద్రంగా ఉన్నాయి.","lab","a quiet museum shelf with labelled boxes of old bones, Indian museum","samples kept safe","Anthropological Survey of India museum",light="gold",motion="pan_right")
B("చివరికి హైదరాబాద్‌లోని సీసీఎంబీ శాస్త్రవేత్తలు రంగంలోకి దిగారు.",
  [ai('lab',"scientists in white cleanroom suits bending over small bone samples in Hyderabad","the Hyderabad team begins","lab",label="హైదరాబాద్ ల్యాబ్"),photo("CCMB Hyderabad","zoom_in")],"CCMB lab")
B("పదేళ్ళకు పైగా సాగిన ఈ పరిశోధన... మన హైదరాబాద్ ల్యాబ్ నుంచే మొదలైంది.",
  [photo("Hyderabad Uppal laboratory","pan_right"),ai('lab',"a sealed ancient DNA lab door with UV light glowing, Hyderabad","years of patient work","lab",motion="zoom_in")],"lab door",callout="10+ ఏళ్ళు",callout_sub="పరిశోధన")
B("హార్వర్డ్ మెడికల్ స్కూల్, బిర్బల్ సాహ్ని సంస్థ, మరెన్నో సంస్థలు కలిసి పనిచేశాయి.",
  [photo("Harvard Medical School","pan_left"),ai('lab',"a team of Indian and American scientists comparing results on a screen","a joint effort","lab",motion="pan_right")],"joint research team")
X("ఆ ప్రత్యేక ల్యాబ్‌ను పదేళ్ళ క్రితమే శాస్త్రవేత్త తంగరాజ్, దివంగత లాల్జీ సింగ్ కలిసి కట్టారు.","lab","two Indian scientists in lab coats inspecting a newly built sealed clean room, 2000s","a lab built for one mystery","CCMB Hyderabad laboratory",light="lab",motion="pan_right")
B("ఇరవై ఎనిమిది మంది పరిశోధకుల అంతర్జాతీయ బృందం... ఎముకల నుంచి నిజం రాబట్టింది.",
  [ai('lab',"a long table of twenty-eight scientists' notebooks and laptops under the lab lights","an international team","lab",motion="zoom_out"),photo("ancient DNA laboratory","pan_right")],"international team")
B("అక్కడే... మొదటి షాక్ తగిలింది!",
  [ai('lab',"a scientist's wide eyes reflected in a screen full of coloured bars","the first shock","lab",camera="extreme close-up, 85 mm lens"),photo("genome sequencing","zoom_in")],"shock in the lab",reveal=True)
# ================= CHAPTER 2: DNA =================
ch(2)
B("మొదట వాళ్ళు డెబ్బై మందికి పైగా అస్థిపంజరాల మైటోకాండ్రియల్ డీఎన్ఏ చూశారు.",
  [ai('lab',"a technician pipetting tiny drops into a rack of tubes","screening seventy skeletons","lab",motion="pan_right"),photo("DNA sequencing laboratory","zoom_in")],"mtDNA screening",callout="70+",callout_sub="అస్థిపంజరాలు")
B("చాలా మందిలో మనకు తెలిసిన భారతీయ లక్షణాలే కనిపించాయి.",
  [ai('lab',"a chart of family-tree lines glowing in warm saffron on a dark screen","the expected Indian lineages","lab",motion="zoom_in"),photo("Indian people genetic","pan_left")],"expected lineages")
B("కానీ చాలా మందిలో... పడమటి యురేషియా ప్రాంతాల లక్షణాలు కనిపించాయి!",
  [ai('lab',"a second cluster of blue lines on the screen separating from the saffron ones","the unexpected cluster","lab",motion="zoom_in"),photo("Eurasia map","pan_right")],"second cluster",reveal=True)
B("అప్పుడు ముప్పై ఎనిమిది మంది పూర్తి జన్యు సమాచారం తీశారు.",
  [ai('lab',"a bone drill producing a thin pile of white powder into a sterile dish","bone powder for DNA","lab",camera="macro shot, 60 mm lens",label="38 మంది"),photo("bone sample DNA","pan_left")],"drilling bone powder",callout="38",callout_sub="పూర్తి జన్యువులు")
B("తొడ ఎముక లోపలి పొడిని డ్రిల్‌తో తీసి, డీఎన్ఏను బయటకు తీశారు.",
  [ai('lab',"a thigh bone fragment clamped under a sterile lamp with a tiny drill","the femur sample","lab",motion="zoom_out"),photo("femur bone","pan_right")],"femur sampling")
X("మొత్తం డెబ్బై ఆరు నమూనాల్లో... ముప్పై ఎనిమిది మందికే పూర్తి జన్యు సమాచారం దొరికింది.","lab","a tray of seventy-six sample vials with thirty-eight glowing green","half the samples worked","DNA sample tubes rack",light="lab")
X("ప్రతి నమూనాను బ్లీచ్ ద్రావణంతో తుడిచి, అతినీలలోహిత కాంతిలో శుభ్రం చేశారు.","lab","gloved hands wiping a bone fragment under violet UV light","cleaning every sample","UV light laboratory",light="lab")
SP("డీఎన్ఏ పాడవకుండా... ఈ పనిని హైదరాబాద్‌లో, ఆపై అమెరికాలోని హార్వర్డ్‌లో, రెండు ల్యాబ్‌లలో మళ్ళీ చేసి సరిచూశారు.",("CCMB Hyderabad","హైదరాబాద్"),("Harvard Medical School","బోస్టన్"))
CL("ఫలితాలు ముప్పై ఎనిమిది మందిని మూడు గుంపులుగా విడదీశాయి!","మూడు గుంపులు",
  [("గుంపు ఏ: 23 మంది, దక్షిణాసియా",True,0.8),("గుంపు బి: 14 మంది, తూర్పు మధ్యధరా",True,2.4),("గుంపు సి: 1, ఆగ్నేయాసియా",True,4.4)],callout="3 గుంపులు",callout_sub="డీఎన్ఏ")
B("మొదటి గుంపులో ఇరవై మూడు మంది... ఇప్పటి భారత ఉపఖండ ప్రజల లక్షణాలే.",
  [ai('pilgrim',"a line of Indian pilgrims of the 9th century in woollen shawls walking along a ridge","the South Asian group","gold",motion="pan_right",label="గుంపు ఏ"),photo("Garhwal pilgrims")],"South Asian group")
B("కానీ వాళ్ళు ఒకే వర్గం కాదు... రకరకాల సమూహాల నుంచి వచ్చినవాళ్ళు.",
  [ai('pilgrim',"travellers of many different faces and clothes mixing on a mountain trail","many communities together","day",motion="zoom_out"),photo("India people diversity","pan_left")],"mixed community")
B("రెండో గుంపులో పద్నాలుగు మంది... ఆశ్చర్యంగా, తూర్పు మధ్యధరా ప్రాంతం వాళ్ళు!",
  [ai('travel',"a small mule caravan of eastern Mediterranean travellers on a dusty road under an Ottoman-era blue sky","the second group","day",motion="pan_left",label="గుంపు బి"),photo("Ottoman Empire 1800")],"Mediterranean group",reveal=True,callout="14",callout_sub="మధ్యధరా వాళ్ళు")
X("పద్నాలుగు మందిలో ఇద్దరు కొంచెం భిన్నంగా కనిపించారు... కానీ గణాంకాల్లో అందరూ ఒకే గుంపే.","lab","a scatter plot with two dots slightly apart from a tight cluster of twelve","two outliers inside one group","scatter plot genetics",light="lab",motion="pan_left")
B("వాళ్ళ జన్యువులు గ్రీసు, క్రీట్ దీవి ప్రజలకే ఎక్కువ దగ్గరగా ఉన్నాయి.",
  [ai('crete',"fishing boats in a small Cretan harbour at sunset with white houses on the hill","closest to Crete","gold",motion="pan_right"),photo("Crete harbour","zoom_in")],"Crete harbour")
B("మూడో గుంపు... ఒకే ఒక్క వ్యక్తి, ఆగ్నేయాసియా లక్షణాలతో!",
  [ai('map',"a single red thread on an old map stretching from Southeast Asia to the Himalaya","one traveller from the east","gold",motion="pan_right",label="గుంపు సి"),photo("Southeast Asia map")],"Southeast Asian individual")
X("ఆ వ్యక్తి జన్యువులు సుమారు ఎనభై రెండు శాతం మలయ్, పద్దెనిమిది శాతం వియత్నామీస్ లక్షణాలతో సరిపోయాయి.","map","two coloured bars labelled in a lab chart, one large one small","a blend of two peoples","Malay Vietnam Southeast Asia",light="lab",callout="82% + 18%",callout_sub="ఆగ్నేయాసియా")
MAP("క్రీట్ నుంచి హిమాలయాల దాకా... ఈ దారి చూడండి.",
  [{"lonlat":[25.1442,35.3387],"label":"క్రీట్","at":0.4},{"lonlat":[79.7317,30.2622],"label":"రూప్‌కుండ్","at":2.2},{"lonlat":[101.6869,3.139],"label":"ఆగ్నేయాసియా","at":3.4}],
  [{"from":[25.1442,35.3387],"to":[79.7317,30.2622],"at":1.0,"color":"#F59E0B","dashed":True},{"from":[101.6869,3.139],"to":[79.7317,30.2622],"at":3.0,"color":"#38BDF8","dashed":True}],[[20.0,0.0],[105.0,40.0]])
B("డీఎన్ఏ చూసిన హార్వర్డ్ పరిశోధకులు... ఇది అస్సలు ఊహించలేదన్నారు.",
  [ai('lab',"a scientist stepping back from a screen with a hand over her mouth in disbelief","nobody expected this","lab",motion="zoom_in"),photo("Harvard University","pan_left")],"stunned researcher")
B("ముప్పై ఎనిమిదిలో ఇరవై మూడు మంది పురుషులు, పదిహేను మంది స్త్రీలు.",
  [ai('lab',"a bar chart of two columns, one taller than the other, glowing on a dark screen","men and women both","lab",motion="zoom_out",label="23 పురుషులు, 15 స్త్రీలు"),photo("scientists bar chart","zoom_in")],"men and women",callout="23 + 15",callout_sub="పురుషులు, స్త్రీలు")
B("సైనికుల గుంపు అయితే అందరూ మగవాళ్ళే ఉండాలి కదా?",
  [ai('pilgrim',"a mixed group of men and women walking together with children's small bundles","not an army","day",motion="pan_left"),photo("pilgrimage family mountain","pan_right")],"mixed travellers")
B("అంతేకాదు... ఒకరికొకరు దగ్గరి బంధువులైన వాళ్ళు ఒక్కరు కూడా లేరు.",
  [ai('lab',"a family-tree diagram with every branch crossed out in red","no relatives","lab",motion="zoom_in"),photo("family tree genealogy","pan_left")],"no relatives",reveal=True)
B("అంటే ఇది ఒకే కుటుంబం కాదు... వేర్వేరు మనుషుల గుంపులు.",
  [ai('pilgrim',"distinct small groups of travellers on separate mountain paths converging near a lake","separate groups","day",motion="zoom_out"),photo("Garhwal trail","pan_right")],"separate groups")
B("సైనికుల ఆయుధాలు గానీ, యుద్ధం జరిగిన గుర్తులు గానీ దొరకలేదు.",
  [ai('bones',"an empty stretch of lake shore stones with no weapons, only a few old bones and a wooden staff","no sign of battle","day",motion="pan_right"),photo("Roopkund artefacts","zoom_in")],"no weapons")
B("వాళ్ళు చనిపోయేటప్పుడు ఆరోగ్యంగానే ఉన్నారు... అంటువ్యాధి ఆధారం కూడా దొరకలేదు.",
  [ai('lab',"a microscope view with clean green cells and no dark spots","no sign of disease","lab",motion="zoom_in",label="ఆరోగ్యంగా"),photo("microscope bacteria","pan_left")],"no epidemic evidence")
CL("అయితే సైంటిస్టులు జాగ్రత్తగా చెప్పారు... అది ఖచ్చితంగా కాదనలేమని.","ఊహలు ఏమయ్యాయి?",
  [("ఒకే సైన్యం: స్త్రీలు ఉన్నారు",False,0.6),("ఒకే కుటుంబం: బంధువులు లేరు",False,2.2),("అంటువ్యాధి: ఆధారం లేదు",False,3.8)])
B("మరి ఇంకో ప్రశ్న మిగిలింది... వీళ్ళందరూ ఒకేసారి చనిపోయారా?",
  [ai('double',"a cutaway of a lake shore showing two distinct layers of bones, deep and shallow","one event or two","dawn",motion="zoom_in"),photo("Roopkund lake","zoom_out",2)],"one event or two",reveal=True)
# ================= CHAPTER 3: DATING =================
ch(3)
B("ఈ ప్రశ్నకు జవాబు ఇచ్చింది ఒక యంత్రం... రేడియో కార్బన్ డేటింగ్!",
  [ai('ams',"a gleaming radiocarbon accelerator in a lab hall","the dating machine","lab",motion="pan_right",label="రేడియో కార్బన్"),photo("radiocarbon dating","zoom_in")],"radiocarbon machine")
X("యంత్రం ఎముకలోని కార్బన్ పరమాణువులను ఒక్కొక్కటిగా లెక్కపెడుతుంది... దాన్ని ఏఎంఎస్ అంటారు.","ams","a mass spectrometer beamline with glowing particles streaming through a vacuum tube","counting atoms one by one","accelerator mass spectrometer",light="lab",motion="pan_right")
B("ఎముకలో కార్బన్ ఎంత మిగిలిందో కొలిస్తే... చనిపోయి ఎన్ని ఏళ్ళయిందో తెలుస్తుంది.",
  [ai('ams',"a glowing readout of decaying atoms on a screen","measuring leftover carbon","lab",motion="zoom_in"),photo("carbon 14 decay","pan_left")],"decay readout")
B("అమెరికాలోని పెన్ స్టేట్ యూనివర్సిటీ ల్యాబ్‌లో ఈ పరీక్షలు చేశారు.",
  [photo("Penn State University Park","pan_right"),ai('ams',"a university lab building in Pennsylvania at dusk with glowing windows","the Penn State lab","gold",motion="zoom_out")],"Penn State lab")
X("ఈ పరీక్ష ముప్పై ఏడు అస్థిపంజరాలకు జరిగింది... అదే ఎముక పొడిలో డీఎన్ఏ, వయసు రెండూ చూశారు.","ams","a single vial of bone powder split into two tubes, one for DNA and one for dating","the same powder, two tests","bone powder laboratory",light="lab",callout="37",callout_sub="తేదీలు")
B("అక్కడి శాస్త్రవేత్తకు ఈ సరస్సు గురించే తెలియదు... కేవలం కోడ్ నంబర్లే!",
  [ai('ams',"a scientist reading a tiny vial label with just a code and the word India","just a code number","lab",camera="over-the-shoulder close-up"),photo("laboratory sample vials","zoom_in")],"mystery sample codes")
B("ఆ ఫలితం చూసి హార్వర్డ్ ప్రొఫెసర్ డేవిడ్ రైక్ అనుమానపడ్డారు.",
  [ai('lab',"a professor in his office frowning at a printed table of dates","suspicion","lab",motion="zoom_in"),photo("David Reich Harvard","pan_left")],"professor doubts")
B("ఎందుకంటే అన్నీ ఒకే కాలానివి కావాలి... కానీ వచ్చినవి వెయ్యేళ్ళ తేడాతో!",
  [ai('double',"two clearly different bone dates written side by side on a lab whiteboard","a thousand years apart","lab",motion="zoom_in"),photo("radiocarbon laboratory","pan_right")],"dates a thousand years apart",reveal=True)
X("అందుకే రైక్ మరిన్ని నమూనాలు పంపారు... ఫలితం మళ్ళీ అదే వచ్చింది, వెయ్యేళ్ళ తేడా!","ams","a courier box of bone powder tubes being sealed for a second test","a second round of tests","laboratory courier samples",light="lab",motion="pan_right")
B("మళ్ళీ మళ్ళీ చూశారు... ఏ తప్పూ లేదు, నమూనాలు కలవలేదు.",
  [ai('ams',"a scientist re-checking sample racks and lab notebooks line by line","double-checking","lab",motion="pan_left"),photo("laboratory notebook","zoom_in")],"rechecking")
B("అప్పుడు తేలింది... ఇది ఒకే విపత్తు కాదు, కనీసం రెండు!",
  [clip(ai('double',"two eras of bones layered in a cutaway beneath the lake, an old pale layer and a newer darker layer, lit by a thin beam","the two events revealed","dawn",camera="slow cutaway view"),
     "a dark lake surface with a thin ripple, still.","the surface becomes transparent and two separate layers of bones glow beneath it, one deep and one near the top.","the layers pulse once as a faint date appears for each.","slow push in and down","water turns glass-like, light beams, no people","deep resonant hum",frm="text",hero=True)],
  "two layers beneath the lake",reveal=True,label="కనీసం రెండు")
D("పేపర్‌లో సైంటిస్టులు రాసింది ఇదే... చూడండి.","Ancient DNA from the skeletons of Roopkund Lake",NAT,"TWO EVENTS",
  ["all of the individuals with South Asian-related ancestry date to ~800 CE (but with evidence of being deposited in more than one event), while all other individuals date to ~1800 CE."],
  ["all other individuals date to ~1800 CE"])
B("మొదటి గుంపు ఏడో శతాబ్దం నుంచి పదో శతాబ్దం మధ్య చనిపోయింది.",
  [ai('pilgrim',"a 9th-century pilgrim group beside a stone shrine in the Himalaya, aged tones","seventh to tenth century","gold",motion="pan_right",label="7-10 శతాబ్దాలు"),photo("Garhwal temple old","zoom_in")],"7th-10th century",callout="7-10 శతాబ్దం",callout_sub="గుంపు ఏ")
B("అంటే సుమారు పన్నెండు వందల ఏళ్ళ క్రితం.",
  [ai('pilgrim',"a faded old stone inscription on a Himalayan temple wall","twelve centuries ago","gold",motion="zoom_in"),photo("Himalayan temple inscription","pan_left")],"twelve centuries ago")
X("ఆ గుంపు ఆహారంలో చాలా రకాలు ఉన్నాయి... వాళ్ళు చాలా సామాజిక వర్గాల నుంచి వచ్చారని సైంటిస్టులు రాశారు.","pilgrim","a market scene of Himalayan villagers of different classes, grain baskets and woollen shawls","many walks of life","Himalayan village market India",light="gold",motion="pan_right")
B("రెండో గుంపు పదిహేడో శతాబ్దం నుంచి ఇరవయ్యో శతాబ్దం మధ్య చనిపోయింది.",
  [ai('travel',"a European-looking eighteenth-century travelling party crossing a Himalayan river ford","the later group","day",motion="pan_right",label="17-20 శతాబ్దాలు"),photo("Ottoman traveller 19th century")],"17th-20th century",callout="17-20 శతాబ్దం",callout_sub="గుంపు బి")
B("అంటే వీళ్ళు చనిపోయి కేవలం కొన్ని వందల ఏళ్ళే అయింది.",
  [ai('travel',"a rusted old brass compass lying among stones by the lake","only a few centuries ago","dawn",motion="zoom_in"),photo("old brass compass","pan_left")],"a few centuries ago")
X("రెండో గుంపు తేదీలు ఒకదానితో ఒకటి కలుస్తున్నాయి... అంటే వాళ్ళు బహుశా ఒకేసారి చనిపోయారు.","double","a lab chart where thirteen date bars overlap into a single block","likely one event","radiocarbon dates chart",light="lab")
B("రెండు గుంపుల మధ్య తేడా... దాదాపు వెయ్యి సంవత్సరాలు!",
  [ai('double',"a long timeline carved in stone with two marks far apart","a thousand-year gap","dawn",motion="pan_right",label="1000 ఏళ్ళు"),photo("timeline history","zoom_in")],"thousand-year gap",reveal=True,callout="1000 ఏళ్ళు",callout_sub="తేడా")
B("కాబట్టి ఒకే సంఘటన అన్న పాత కథ... పూర్తిగా కూలిపోయింది.",
  [ai('bones',"a toppled stone cairn at the lake edge, stones scattered","the old story collapses","dawn",motion="zoom_out"),photo("Roopkund","pan_left",3)],"old theory collapses")
X("ఇది రేడియో కార్బన్ శక్తి అని ఒక పరిశోధకుడు అన్నారు... ఒకే విపత్తు అని అందరూ అనుకున్నారు కదా!","ams","a thin red line of a timeline snapping into two on a dark screen","the one-event story breaks","radiocarbon laboratory",light="lab")
B("ఇంకా విచిత్రం... మొదటి గుంపులోనే కొందరి మధ్య వందల ఏళ్ళ తేడా ఉంది!",
  [ai('double',"a lab chart with two overlapping bars that do not touch for two bone samples","even the first group is split","lab",motion="zoom_in"),photo("radiocarbon calibration","pan_right")],"first group split")
SP("అంటే ఇక్కడ మనుషులు ఒక్కసారి కాదు... చాలాసార్లు చనిపోయారు.",("Garhwal Himalaya pilgrimage","ఏడు-పది శతాబ్దాలు"),("Ottoman Empire 19th century","పదిహేడు-ఇరవై శతాబ్దాలు"))
B("మరి మొదటి గుంపు చనిపోయింది వడగండ్లలోనా? దానికి ఆధారం ఏంటి?",
  [ai('hail',"a pilgrim's cane staff half buried in white hail stones at the lake edge","did the hail kill them","storm",motion="zoom_in"),photo("hail ice stones","pan_left")],"hail evidence?")
B("ఎముకలను పరిశీలించిన ఒక పాత నివేదిక... ముగ్గురికి మానని పగుళ్ళు ఉన్నాయని చెప్పింది.",
  [ai('bones',"a skull with a clean old fracture line lying on stones, scientific documentary lighting","healed never","lab",camera="close-up, 85 mm lens",motion="zoom_in"),photo("osteology skull","pan_right")],"skull fractures",callout="3",callout_sub="మానని పగుళ్ళు")
B("అవి పెద్ద వడగండ్ల దెబ్బలు కావచ్చని ఆ నివేదిక ఊహించింది.",
  [ai('hail',"a hailstone as big as a fist resting on a pile of stones","a hailstone's size","storm",motion="zoom_in"),photo("large hailstone","pan_left")],"giant hailstone")
B("అందుకే కొందరు యాత్రికులు రాజ్ జాత్‌లో బలయ్యారన్నది నమ్మదగిన ఊహే.",
  [ai('pilgrim',"a long line of pilgrims with a shawl-covered palanquin in sleet on a high path","plausible for some","storm",motion="pan_right"),photo("Raj Jat pilgrimage","zoom_in")],"pilgrims in storm")
X("ఈ తేడా చిన్నది కాదు... అంటే ఒక సహస్రాబ్ది, వెయ్యి సంవత్సరాల కాలం.","double","an hourglass with a thousand years of sand sitting beside a skull on a stone","a whole millennium","hourglass history",light="dawn",motion="zoom_out")
X("ఆ యాత్ర కథ చాలా పాతదే అనడానికి ఇది ఒక సూచన.","pilgrim","carved stone steps leading up to an ancient hill shrine in morning mist","an old tradition","ancient Uttarakhand temple",light="dawn")
B("ఎనిమిది నుంచి పది శతాబ్దాల నాటి గుడి శాసనాలు, ఆ యాత్ర పాతదే అని సూచిస్తాయి.",
  [photo("Himalayan temple inscription","pan_right"),ai('pilgrim',"an ancient stone temple in Chamoli, moss on carved walls","an old pilgrimage","gold",motion="zoom_out")],"old temples")
B("అంటే జానపద పాటలో కొంత నిజం ఉండవచ్చు... కానీ రెండో గుంపు ఎవరు?",
  [ai('lake',"the lake at dusk with a faint line of lantern light on the far shore","who were the others","night",motion="zoom_out"),photo("Roopkund","pan_right",4)],"who were the others",reveal=True)
# ================= CHAPTER 4: THE MEDITERRANEAN GROUP =================
ch(4)
B("ఇప్పుడు అసలు పెద్ద రహస్యం... ఆ పద్నాలుగు మంది విదేశీయులు.",
  [ai('travel',"fourteen small silhouettes of travellers crossing a snowfield at dusk","fourteen strangers","night",motion="pan_right",label="14 విదేశీయులు"),photo("Himalaya snow dusk")],"fourteen strangers")
B("వాళ్ళ ఆహారం కూడా వేరు... ఎముకల్లోని కార్బన్ ఆ విషయం చెప్పింది.",
  [ai('lab',"a bone sample with isotope numbers glowing beside it","food written in bone","lab",motion="zoom_in"),photo("stable isotope laboratory","pan_left")],"isotope analysis")
B("మన వాళ్ళు చిరుధాన్యాలు కూడా తినేవాళ్ళు... జొన్న, సజ్జ లాంటివి.",
  [ai('pilgrim',"a woman grinding millet in a Himalayan village kitchen with baskets of grain","millet eaters","gold",motion="pan_right"),photo("millet grain India","zoom_in")],"millet diet")
B("కానీ ఆ విదేశీయుల్లో చిరుధాన్యాల గుర్తులు దాదాపు లేవు.",
  [ai('travel',"a loaf of dark bread and a wheat sheaf on a rough cloth","wheat not millet","day",motion="zoom_in"),photo("wheat barley field","pan_left")],"wheat not millet")
B("వాళ్ళు గోధుమ, బార్లీ, బియ్యం లాంటి పంటలు తిన్నట్టు కనిపించింది.",
  [ai('travel',"a table with barley bread, grains and olive oil in a stone house","wheat barley rice","gold",motion="pan_right"),photo("barley wheat grain","zoom_in")],"their meals")
B("రెండు గుంపుల ఆహారంలో తేడా... కేవలం యాదృచ్ఛికం కాదని గణాంకాలు చెప్పాయి.",
  [ai('lab',"a statistical scatter plot with two clearly separated clusters of points","not chance","lab",motion="zoom_in"),photo("scatter plot statistics","pan_left")],"two diet clusters",callout="p = 0.00022",callout_sub="గణాంకాల పరీక్ష")
X("మధ్యధరా గుంపు ఆహార సంఖ్యలన్నీ ఒకే చిన్న పరిధిలో ఉన్నాయి... మన వాళ్ళవి మాత్రం చాలా విస్తృతంగా ఉన్నాయి.","lab","two bars on a chart, one narrow and one very wide, labelled in Telugu","narrow versus wide diets","diet isotope chart",light="lab",motion="pan_right")
B("ఈ ఆహారపు గుర్తులు... వాళ్ళ చివరి పది, ఇరవై ఏళ్ళ జీవితాన్ని చెబుతాయి.",
  [ai('lab',"a thigh bone cross-section with growth lines lit from behind","last twenty years of life","lab",motion="zoom_in"),photo("bone cross section","pan_right")],"bone collagen")
B("వాళ్ళ డీఎన్ఏ సరిపోయింది... ఇప్పటి క్రీట్ దీవి ప్రజలతోనే.",
  [ai('crete',"a Cretan old man and woman in a village square, seen from behind, olive trees","closest living match","day",motion="pan_left"),photo("Crete village","zoom_in")],"closest to Crete today")
B("కానీ క్రీట్‌లోనే పుట్టారని కాదు... దగ్గర ప్రాంతం నుంచి అయి ఉండవచ్చు.",
  [ai('map',"a circle drawn loosely around the eastern Mediterranean on an old map, not a pin","a region, not a village","gold",motion="zoom_out"),photo("eastern Mediterranean map","pan_right")],"a region not a village")
B("వీళ్ళు అలెగ్జాండర్ సైన్యం వారసులా? అని సైంటిస్టులు ఆలోచించారు.",
  [ai('royal',"a Greek-style marble statue head of a ruler in a ruined stone hall in North India","the Alexander idea","gold",motion="pan_right",label="అలెగ్జాండర్?"),photo("Alexander the Great statue","zoom_in")],"Alexander idea")
B("కానీ కాదని తేలింది... అలా అయితే స్థానిక భారతీయ రక్తం కలిసి ఉండాలి.",
  [ai('lab',"a blended colour-bar chart with a missing local component","no local mixing","lab",motion="zoom_in"),photo("population genetics chart","pan_left")],"no mixing")
X("ఇంకో విషయం... ఆ గుంపు హిందూ యాత్రలో పాల్గొనడం చాలా ఆశ్చర్యం అని పేపర్ రాసింది.","travel","travellers in wool coats standing outside a Himalayan shrine looking uncertain","an unlikely pilgrim","foreign travellers Himalaya 19th century",light="day",motion="pan_right")
X("ఆగ్నేయాసియా వ్యక్తి అయితే హిందూ యాత్రలో ఉండడం కొంచెం నమ్మదగినదని కూడా సైంటిస్టులు రాశారు.","travel","a lone traveller with light brown skin and a woven hat at a mountain shrine","a more likely pilgrim","Southeast Asian traveller 19th century",light="gold")
B("పైగా వాళ్ళలో జన్యు వైవిధ్యం ఎక్కువ... బంధుత్వాలు లేని మనుషులు.",
  [ai('lab',"a colourful diverse genetic-diversity diagram on a lab screen","diverse unrelated people","lab",motion="pan_right"),photo("genetic diversity","zoom_in")],"genetic diversity")
D("సైంటిస్టులు ఇచ్చిన అంచనా ఇది... ఈ వాక్యం చూడండి.","Ancient DNA from the skeletons of Roopkund Lake",NAT,"OTTOMAN ERA",
  ["the data suggest instead that what we have sampled is a group of unrelated men and women who were born in the eastern Mediterranean during the period of Ottoman political control."],
  ["unrelated men and women who were born in the eastern Mediterranean during the period of Ottoman political control"])
B("వాళ్ళ ఆహారం సముద్రం కంటే నేల మీద పంటలదే... కాబట్టి లోపలి ప్రాంతంలో బతికి ఉండవచ్చు.",
  [ai('travel',"an inland Anatolian-style farming village with stone houses and wheat fields far from the sea","an inland home","day",motion="pan_left"),photo("inland Greece village","zoom_in")],"inland homeland")
B("మరి అంత దూరం వాళ్ళు ఎందుకు వచ్చారు? తీర్థయాత్రకా?",
  [ai('travel',"a tired traveller sitting on a rock at a high pass looking toward distant peaks","why so far","dawn",motion="zoom_in"),photo("Himalaya pass traveller","pan_right")],"why so far")
B("నందాదేవి యాత్రపై పుస్తకం రాసిన ప్రొఫెసర్ విలియం సాక్స్... అది అర్థం లేని మాట అన్నారు.",
  [ai('lab',"an academic's desk with a book on Himalayan pilgrimage and handwritten notes","the expert says no","gold",motion="zoom_in"),photo("Heidelberg University","pan_left")],"professor Sax")
B("ఎందుకంటే యాత్రికులు ఈ సరస్సు దగ్గర ఆగరు... నమస్కారం చేసి వెళ్ళిపోతారు.",
  [ai('pilgrim',"pilgrims briefly bowing at the lake edge before hurrying on up the trail","a quick nod and onward","day",motion="pan_right"),photo("Nanda Devi pilgrims","zoom_in")],"pilgrims hurry past")
B("కాబట్టి ఆ విదేశీయులు యాత్ర కోసం వచ్చారనుకోవడం కష్టం.",
  [ai('travel',"a lone mule standing by a signless crossroads in the mountains","not a pilgrimage","dawn",motion="zoom_in"),photo("mule Himalaya","pan_left")],"not a pilgrimage")
B("మరి వాళ్ళు ఎవరు? సాహసికులా? వ్యాపారులా? ఎవరికీ తెలియదు.",
  [clip(ai('travel',"a faint line of travellers vanishing into swirling snow high in the Himalaya","the strangers disappear","night",camera="locked wide shot, 35 mm lens"),
     "a small group of cloaked travellers walks across a pale snowfield at dusk.","the wind drives snow across the frame and the figures grow faint.","the snow clears to an empty slope with only footprints fading.","slow push in, locked-off then drift","wind-blown snow, figures vanishing in the haze, no faces visible","howling wind, soft crunch of snow",frm="text")],
  "travellers vanishing",reveal=True)
# ================= CHAPTER 5: THE OPEN MYSTERY =================
ch(5)
B("సైంటిస్టులు నిజాయితీగా ఒప్పుకున్నారు... వాళ్ళు ఎందుకు వచ్చారో మాకు తెలియదు.",
  [ai('lab',"a researcher at a window looking toward a snowy range, papers on the desk","we do not know","gold",motion="zoom_in"),photo("Birbal Sahni Institute Lucknow","pan_right")],"researchers admit")
X("డేవిడ్ రైక్ అన్నారు... ఇంత దూరం వచ్చిన మధ్యధరా మనుషులు... ఇక్కడ ఎలా చనిపోయారన్నది పెద్ద ప్రశ్న.","lab","a professor in a library looking at a map of the Himalaya and the Mediterranean","the biggest question","Harvard Medical School library",light="gold")
X("ఈ సరస్సు స్థానికులకే కాదు, ప్రపంచం నలుమూలల నుంచి సందర్శకులను రప్పించిందని ఆ పరిశోధకులు భావిస్తున్నారు.","map","paths from many continents converging on a small dot in the Himalaya on an old map","visitors from across the globe","world map old routes",light="gold",motion="zoom_out")
D("డాక్టర్ నీరజ్ రాయ్ మాటలే ఇవి... ఈ వాక్యం చూడండి.","DNA study deepens mystery of lake full of skeletons","National Geographic, Kristin Romey, 20 Aug 2019","NO ANSWER YET",
  ["We have tried to answer all possible sources of genetic ancestries of [the] Roopkund skeletons but failed to answer why Mediterranean people were traveling to this lake and what they were doing here."],
  ["failed to answer why Mediterranean people were traveling to this lake"])
B("వాళ్ళు ఎలా చనిపోయారో కూడా... ఇప్పటికీ తెలియదు.",
  [ai('lake',"the lake shore at dusk with a single skull and long shadows","how did they die","night",motion="zoom_out"),photo("Roopkund","pan_left",5)],"how did they die")
B("ఆ రోజుల్లో విదేశీ గుంపు ఇక్కడ చనిపోయినట్టు... ఎవరైనా రాసి ఉంటారేమో!",
  [ai('map',"an old handwritten travel diary page and a quill beside a candle","an archive might hold the answer","gold",motion="zoom_in"),photo("old manuscript archive","pan_right")],"old records")
B("పాత రికార్డులు వెతకాలని... ఆ పేపర్ సూచించింది.",
  [ai('map',"shelves of dusty colonial-era record books in an archive room","searching the archives","gold",motion="pan_left"),photo("colonial archive records","zoom_in")],"archive shelves")
X("ఇది ఇంకా మొదటి అడుగే... మరెన్నో పరిశోధనలు రావాలని ఆ సైంటిస్టులు ఆశిస్తున్నారు.","lab","a researcher opening a new folder labelled Roopkund on a laptop at dawn","only the first step","researcher laboratory India",light="dawn",motion="zoom_in")
X("ఈ ప్రపంచ రహస్యంలో... మన హైదరాబాద్ ల్యాబ్ పెద్ద పాత్ర పోషించింది.","lab","a Hyderabad lab corridor with a framed paper on the wall, warm evening light","Hyderabad's role","CCMB Hyderabad",light="gold",motion="pan_right")
X("ఇలాంటి చోట్ల పాత పద్ధతులు పనిచేయవు... డీఎన్ఏ, ఆహారపు గుర్తులు, కార్బన్ తేదీలే చరిత్రను చెబుతాయి.","lab","three glowing tubes labelled DNA, isotope and carbon dating on a lab bench","modern tools open old doors","ancient DNA research",light="lab",motion="zoom_in")
B("మరి ఎనిమిది వందల మంది ఒకేసారి చనిపోయారన్న కథ... తప్పని తేలింది.",
  [ai('bones',"the shoreline of bones under heavy clouds, a quiet verdict","the old story is wrong","dawn",motion="zoom_out"),photo("Roopkund","pan_right",6)],"verdict",reveal=True)
B("నిజం ఇది: కనీసం రెండు వేర్వేరు కాలాల్లో, వేర్వేరు ప్రాంతాల మనుషులు.",
  [ai('double',"two timelines of footprints on the shore, one worn and old, one fresh, converging at the water","two times, two peoples","dawn",motion="zoom_in"),photo("Himalaya trail footprints","pan_left")],"two times, two peoples")
B("ఒక మంచు సరస్సు... వెయ్యేళ్ళ తేడాతో రెండు కథలు దాచుకుంది.",
  [ai('lake',"the dark round lake sealed under thin ice with golden light touching the rim","two stories under one lake","gold",motion="zoom_out"),photo("Roopkund lake sunrise","zoom_in")],"two stories one lake")
X("ఈ కథ ఒక పాఠం చెబుతుంది... అందరూ నమ్మే కథ కూడా తప్పు కావచ్చు, ఆధారాలే నిజం చెబుతాయి.","lake","a stone cairn at the lake with a first ray of sunrise on it","evidence over legend","Himalaya sunrise cairn",light="gold",motion="zoom_out")
X("మొత్తానికి ఈ ఎముకలు ఒక్కటే చెబుతున్నాయి... చరిత్ర మనం అనుకున్నంత సులభం కాదు.","bones","one skull on a stone with a thin beam of sunrise across the lake","history is never simple","Himalaya sunrise lake",light="gold",motion="zoom_in")
B("ఇప్పటికీ ఎముకలు అక్కడే ఉన్నాయి... కానీ ట్రెక్కర్ల చేతుల్లో మాయమవుతున్నాయి.",
  [ai('trek',"an empty patch of ground where bones once lay, with a small boot print","bones vanishing","dawn",motion="pan_right"),photo("Roopkund trek","pan_left")],"bones disappearing")
B("ఆ ఎముకలు పోతే... ఈ కథ చెప్పే సాక్ష్యం కూడా పోతుంది.",
  [ai('bones',"a single skull on a stone, cold dawn light, deep shadow","evidence disappearing","dawn",motion="zoom_in",camera="close-up, 85 mm lens"),photo("Roopkund","zoom_in",7)],"evidence disappearing")
B("కాబట్టి చివరి ప్రశ్న... హిమాలయాల్లో ఆ గ్రీకు గుంపు నిజంగా ఏం వెతుకుతూ వచ్చింది?",
  [clip(ai('travel',"a small group of silhouetted travellers standing on a high ridge looking down at a lake at dawn","what were they searching for","dawn",camera="wide cinematic shot, 28 mm lens"),
     "dark silhouettes of travellers stand on a ridge, the lake dark below.","the first sun ray strikes the peaks behind them and spreads golden light across the lake.","the figures turn and walk on, shrinking against the vast mountains.","slow pull back, gentle rise","sunrise light spreading, wind in cloaks, no faces visible","soft wind, a distant bell",frm="text",hero=True)],
  "silhouettes on the ridge",reveal=True,label="ఏం వెతికారు?")
B("ఈ రహస్యం మీకు ఏమనిపించింది? వాళ్ళు ఎవరై ఉంటారు? కామెంట్‌లో చెప్పండి.",
  [ai('lake',"a quiet last view of the lake and mountains under stars","a question for you","night",motion="zoom_out"),photo("Himalaya night stars","pan_right")],"last view of the lake")
B("ప్రపంచం దాచిన ఇలాంటి అసలు నిజాల కోసం, సబ్‌స్క్రైబ్ చేసుకోండి.",
  [ai('map',"an old map slowly unfolding to reveal another hidden place","the next secret","gold",motion="pan_right"),photo("old map","zoom_in")],"next secret")

CHAPTERS=["మంచు కింద అస్థిపంజరాలు","నందాదేవి కోపం కథ","డీఎన్ఏ చెప్పిన నిజం","వెయ్యేళ్ళ తేడా","గ్రీసు నుంచి హిమాలయాలకు?","ఇంకా తెలియని రహస్యం"]

# ================= METADATA, CLAIMS =================
def idx(*keys):
    out=[]
    for k in keys:
        hits=[i for i,b in enumerate(BEATS) if k in b["narration"]]
        if not hits: raise SystemExit(f"claim key not found: {k}")
        out+=hits
    return sorted(set(out))
N="https://www.nature.com/articles/s41467-019-11357-9"
NG="https://www.nationalgeographic.com/premium/article/dna-study-deepens-mystery-lake-skeletons-roopkund"
MPI="https://www.shh.mpg.de/1438702/roopkund-lake-nayak"
PSU="https://www.psu.edu/news/research/story/secrets-skeleton-lake"
TRI="https://www.tribuneindia.com/2009/20090205/dplus1.htm"
def cl(claim,keys,status,srcs,quote): return {"claim":claim,"beats":idx(*keys),"status":status,"sources":srcs,"quote":quote}
CLAIMS=[
 cl("Roopkund Lake lies at over 5,000 m (5,029 m) in the Himalaya and is known as Skeleton Lake.",["హిమాలయాల్లో ఒక సరస్సు","ఇది కట్టుకథ కాదు","ఐదు వేల మీటర్ల","నలభై మీటర్లే","అస్థిపంజరాల సరస్సు అనీ","రోజుల తరబడి కొండలు"],"fact",[N,MPI],"Situated at over 5,000 meters above sea level in the Himalayan Mountains, Roopkund Lake is home to the scattered skeletal remains of several hundred individuals of unknown origin."),
 cl("National Geographic puts the skeletons at as many as 800 people; the paper says several hundred.",["ఎనిమిది వందల మంది వరకూ"],"fact",[NG,N],"Roopkund, a remote lake high in the Indian Himalaya, is home to one of archaeology's spookiest mysteries: the skeletons of as many as 800 people."),
 cl("The lake is frozen for most of the year; the skeletons are visible only briefly when the snow melts.",["చాలా నెలలు సరస్సు"],"fact",[NG,TRI],"The lake is a little more than 100 feet in diameter and is frozen 11 months of the year."),
 cl("Local folklore: a king and queen on a pilgrimage to Nanda Devi's shrine, with attendants, were struck down for their celebratory behaviour.",["నందాదేవి అనే పర్వత దేవత","ఒక రాజు, రాణి","ఆటపాటలతో","సైన్స్ పేపర్‌లో కూడా"],"legend",[N,NG,PSU],"Local folklore describes a pilgrimage to the nearby shrine of the mountain goddess, Nanda Devi, undertaken by a king and queen and their many attendants, who—due to their inappropriate, celebratory behavior—were struck down by the wrath of Nanda Devi."),
 cl("A folk song says an enraged Nanda Devi struck the procession down with 'iron balls' thrown from the sky.",["అప్పుడు కోపంతో","అంటే పెద్ద పెద్ద వడగండ్ల","జానపద పాటగా","నాట్యగత్తెలు"],"legend",[NG,N],"In response, an enraged Nanda Devi struck the group down with “iron balls” thrown from the sky."),
 cl("The Nanda Devi Raj Jat pilgrimage takes place every 12 years.",["పన్నెండేళ్ళకు"],"fact",[N,NG],"the Nanda Devi Raj Jat pilgrimage which today occurs every 12 years"),
 cl("The pilgrimage route passes near Roopkund Lake.",["ఆ యాత్ర దారి"],"fact",[N,NG],"The approximate route of the Nanda Devi Raj Jat pilgrimage relative to Roopkund Lake is shown in the inset."),
 cl("Earlier proposals: an army or traders caught in a storm, an epidemic, or one catastrophic event; most assumed a single event.",["ఇంకో ఊహ","మూడో ఊహ","అందరి నమ్మకం","అందుకే యాత్రికులు","ఎంత పాతవి","మొదటి డీఎన్ఏ పరీక్షలు"],"fact",[N,PSU],"It was proposed that all of these people were killed by a single catastrophic event, perhaps a rockslide, or maybe a deadly epidemic."),
 cl("The site is disturbed by rockslides and by visitors who moved bones, so it was never systematically studied.",["చెదిరిపోయింది","ట్రెక్కింగ్ చేసేవాళ్ళు","సరైన పరిశోధనే","భద్రంగా ఉన్నాయి"],"fact",[N,PSU,NG],"Skeletal remains of these ancient people are scattered around the lake, partly due to rockslides, as well as visitors handling and moving the bones around."),
 cl("The study was a decade-plus effort by 28 researchers, led from CCMB Hyderabad with Harvard Medical School and BSIP Lucknow.",["సీసీఎంబీ","పదేళ్ళకు పైగా","హార్వర్డ్ మెడికల్","ఇరవై ఎనిమిది మంది","ప్రత్యేక ల్యాబ్‌ను"],"fact",[MPI,N,PSU],"The current publication, the final product of a more than decade-long study that presents the first whole genome ancient DNA data from India"),
 cl("Mitochondrial DNA of over 70 skeletons first showed many typical-Indian but also many West Eurasian haplogroups.",["డెబ్బై మందికి","చాలా మందిలో మనకు","పడమటి యురేషియా"],"fact",[N,MPI],"many of the individuals possessed mitochondrial haplogroups typical of present-day Indian populations, we also identified a large number of individuals with haplogroups that would be more typical of populations from West Eurasia"),
 cl("Genome-wide data was obtained from 38 skeletons, from powder drilled from long bones; they form three groups.",["ముప్పై ఎనిమిది మంది పూర్తి","తొడ ఎముక","ఫలితాలు ముప్పై ఎనిమిది","బ్లీచ్ ద్రావణంతో","రెండు ల్యాబ్‌లలో","డెబ్బై ఆరు నమూనాల్లో"],"fact",[N,MPI,PSU],"We obtained genome-wide data from 38 individuals by extracting DNA from powder drilled from long bones"),
 cl("Group A: 23 individuals with South Asian ancestry, drawn from a diversity of groups.",["మొదటి గుంపులో","వర్గం కాదు"],"fact",[N,MPI,NG],"Individuals in Roopkund_A (n = 23) fall along a genetic gradient that includes most present-day South Asians."),
 cl("Group B: 14 individuals with eastern Mediterranean ancestry, closest to present-day Greek and Cretan groups.",["రెండో గుంపులో","గ్రీసు, క్రీట్","ఇద్దరు కొంచెం భిన్నంగా"],"fact",[N,MPI,NG],"Roopkund_B has ancestry most closely matching Greek and Cretan groups"),
 cl("One individual had Southeast Asian-related ancestry.",["మూడో గుంపు","క్రీట్ నుంచి హిమాలయాల దాకా","ఎనభై రెండు శాతం"],"fact",[N,MPI],"We also identify one individual with Southeast Asian-related ancestry."),
 cl("The 38 include 23 genetic males and 15 females, hard to reconcile with a military expedition.",["ముప్పై ఎనిమిదిలో ఇరవై మూడు","సైనికుల గుంపు అయితే"],"fact",[N,NG],"The relatively similar proportions of males and females is difficult to reconcile with the suggestion that these individuals might have been part of a military expedition."),
 cl("No relative pairs (3rd degree or closer) among the sequenced individuals.",["ఒకరికొకరు దగ్గరి","అంటే ఇది ఒకే కుటుంబం"],"fact",[N,NG],"We detected no relative pairs (3rd degree or closer) among the sequenced individuals"),
 cl("No weapons or combat signs, the people were healthy, and no pathogen DNA was found (with a caution that it may be too faint).",["సైనికుల ఆయుధాలు","వాళ్ళు చనిపోయేటప్పుడు","అయితే సైంటిస్టులు జాగ్రత్తగా"],"fact",[N,NG],"We also found no evidence that the individuals were infected with bacterial pathogens, providing no support for the suggestion that these individuals died in an epidemic, although we caution that failure to find evidence for pathogen DNA in long bone powder may simply reflect the fact that it was present at too low a concentration to detect"),
 cl("Group A dates to the 7th-10th centuries CE (about 1,100-1,400 years ago); Group B and C to the 17th-20th centuries (100-400 years ago).",["పేపర్‌లో సైంటిస్టులు","మొదటి గుంపు ఏడో","అంటే సుమారు పన్నెండు","రెండో గుంపు పదిహేడో","కొన్ని వందల ఏళ్ళే"],"fact",[N,MPI,PSU,NG],"the calibrated dates for individuals assigned to the Roopkund_A group ranging from the 7th–10th centuries CE, and the calibrated dates for individuals assigned to the Roopkund_B group ranging from the 17th–20th centuries"),
 cl("The two main groups are about 1,000 years apart, so the skeletons come from at least two separate events.",["ఎందుకంటే అన్నీ ఒకే కాలానివి","అప్పుడు తేలింది","రెండు గుంపుల మధ్య","కాబట్టి ఒకే సంఘటన","అంటే ఇక్కడ మనుషులు","రెండో గుంపు తేదీలు","ఒక సహస్రాబ్ది"],"fact",[N,PSU,MPI],"These results demonstrate that the skeletons of Roopkund Lake perished in at least two separate events."),
 cl("Radiocarbon dating was done at the Penn State lab; the lab scientist only had code numbers, and the first results surprised Reich, who asked for a re-check that found nothing wrong.",["రేడియో కార్బన్ డేటింగ్","ఎముకలో కార్బన్","పెన్ స్టేట్","కోడ్ నంబర్లే","అనుమానపడ్డారు","మళ్ళీ మళ్ళీ","ముప్పై ఏడు అస్థిపంజరాలకు","రేడియో కార్బన్ శక్తి","రైక్ మరిన్ని","ఏఎంఎస్ అంటారు"],"fact",[PSU,N],"The AMS calculated that the seven or so samples tested from Roopkund didn't all date to the same time period. In fact, the samples were about 1,000 years apart."),
 cl("Even within Group A, some individuals' 95% date ranges do not overlap (675-769 CE vs 894-985 CE).",["ఇంకా విచిత్రం"],"fact",[N,NG],"for example individual I6943 dates to 675–769 CE, while individual I6941 dates to 894–985 CE"),
 cl("An osteological report found three individuals with unhealed compression fractures and suggested a hailstorm; some skulls show unhealed fractures.",["ముగ్గురికి","అవి పెద్ద వడగండ్ల","ఎముకలను పరిశీలించిన","మరి మొదటి గుంపు"],"fact",[N,NG],"the report hypothesizes that these injuries could have transpired during a violent hailstorm of the type that sometimes occurs in the vicinity of Roopkund Lake"),
 cl("The authors view a mass death during a pilgrimage as a plausible explanation for at least some Group A individuals; nearby inscriptions of the 8th-10th centuries suggest an early pilgrimage.",["అందుకే కొందరు యాత్రికులు","ఎనిమిది నుంచి పది","జానపద పాటలో కొంత","ఆ యాత్ర కథ చాలా పాతదే"],"fact",[N,NG],"We view the hypothesis of a mass death during a pilgrimage event as a plausible explanation for at least some of the individuals in the Roopkund_A cluster."),
 cl("Diet isotopes: Group A varied (C3 and C4, millet); Group B ate C3 crops like wheat, barley and rice with very little millet; the difference is significant (p = 0.00022); femur collagen reflects the last 10-20 years of life.",["వాళ్ళ ఆహారం కూడా వేరు","మన వాళ్ళు చిరుధాన్యాలు","కానీ ఆ విదేశీయుల్లో","వాళ్ళు గోధుమ","రెండు గుంపుల ఆహారంలో","ఈ ఆహారపు గుర్తులు","వాళ్ళ ఆహారం సముద్రం","ఆహార సంఖ్యలన్నీ","ఆ గుంపు ఆహారంలో"],"fact",[N,MPI,NG],"The difference in the δ13C distribution between the Roopkund_A and Roopkund_B groupings is highly significant (p = 0.00022 from a two-sided Mann-Whitney test)."),
 cl("Group B is consistent with forming a clade only with present-day Crete, but this does not mean they came from Crete itself.",["వాళ్ళ డీఎన్ఏ సరిపోయింది","కానీ క్రీట్‌లోనే"],"fact",[N,MPI,NG],"These results by no means imply that the Roopkund_B individuals originated in the island of Crete itself"),
 cl("The authors considered Indo-Greek descendants of Alexander but judged it unlikely; they suggest unrelated men and women born in the eastern Mediterranean under Ottoman control, perhaps living inland.",["అలెగ్జాండర్","కానీ కాదని","పైగా వాళ్ళలో","సైంటిస్టులు ఇచ్చిన అంచనా","సముద్రం కంటే"],"disputed",[N,MPI,NG],"the data suggest instead that what we have sampled is a group of unrelated men and women who were born in the eastern Mediterranean during the period of Ottoman political control."),
 cl("Heidelberg anthropologist William Sax says a pilgrimage explanation for the Mediterranean group 'wouldn't make any sense'; pilgrims give the lake little attention.",["నందాదేవి యాత్రపై","ఎందుకంటే యాత్రికులు","కాబట్టి ఆ విదేశీయులు","హిందూ యాత్రలో పాల్గొనడం","హిందూ యాత్రలో ఉండడం"],"fact",[NG,N],"“When pilgrims get up to [Roopkund], they're scrambling because they have much farther to go, so they sort of stop and briefly show a bit of respect, if you will—but it's not and never has been terribly important for the pilgrimage itself,”"),
 cl("Researchers do not know why the Mediterranean group was at the lake or how they died; archival research on foreign travellers is suggested.",["సైంటిస్టులు నిజాయితీగా","డాక్టర్ నీరజ్","ఎలా చనిపోయారో","ఆ రోజుల్లో విదేశీ","పాత రికార్డులు","మరి వాళ్ళు ఎవరు","కాబట్టి చివరి ప్రశ్న","మరి ఇంకో ప్రశ్న","డేవిడ్ రైక్ అన్నారు","సందర్శకులను రప్పించిందని","మొదటి అడుగే","పెద్ద పాత్ర పోషించింది"],"fact",[NG,MPI,N],"It is still not clear what brought these individuals to Roopkund Lake or how they died,"),
 cl("Bones are being removed by visitors; most skeletons were stolen over the years according to local officials (2009).",["ట్రెక్కర్ల చేతుల్లో","ఆ ఎముకలు పోతే"],"fact",[TRI,N,NG],"Most skeletons and bones have been stolen over the years with only a few skulls and bones remaining around the frozen lake."),
 cl("The single-catastrophe story is refuted: the skeletons come from at least two periods and different origins.",["మరి ఎనిమిది వందల మంది ఒకేసారి","నిజం ఇది","ఒక మంచు సరస్సు","ఇలాంటి చోట్ల పాత పద్ధతులు"],"fact",[N,MPI,NG],"These findings refute previous suggestions that the skeletons of Roopkund Lake were deposited in a single catastrophic event."),
]

def narr_words(bs): return sum(len(b["narration"].split()) for b in BEATS)
if __name__=="__main__":
    out=sys.argv[1]
    sh=lambda a,b,t:{"from":idx(a)[0],"to":idx(b)[0],"title":t}
    board={
     "topic":"Roopkund Skeleton Lake: Himalayan skeletons, the 2019 DNA study and the Mediterranean mystery",
     "category":"history",
     "angle":"the Skeleton Lake story told as a detective case: the Nanda Devi legend and 'single storm' theory, then what 38 genomes, radiocarbon dates (Penn State) and diet isotopes actually showed: three groups, two eras ~1,000 years apart, a Mediterranean group nobody can explain, and an honest open question",
     "title":"హిమాలయాల్లో అస్థిపంజరాల సరస్సు... గ్రీకులు ఎందుకొచ్చారు?! | Roopkund Skeleton Lake DNA Mystery",
     "thumbnail_text":"రూప్‌కుండ్ సరస్సులో|గ్రీకులు?!",
     "thumbnail_visual":"a small black Himalayan lake at dawn with dozens of pale skulls and bones on the icy shore, snow peaks behind, a thin red glow on the horizon; ONE clear mystery detail: a single skull in the foreground with a glowing blue DNA double helix hovering above it; eerie, saturated cold blue and blood red, subject in the upper two thirds",
     "thumbnail_badge":"నిజమైన కథ",
     "thumbnail_variants":[{"text":"వెయ్యేళ్ళ తేడా|ఒకే సరస్సు?!","visual":"a frozen Himalayan lake cut in half: left side medieval pilgrims' bones, right side a different group of travellers' bones, a glowing number 1000 between them"},
                           {"text":"800 మంది|ఎవరు?!","visual":"hundreds of skulls on an icy shore in a huge saturated scene with a lone red-circled skull in the centre"}],
     "description":["హిమాలయాల్లో ఐదు వేల మీటర్ల పైన ఉన్న రూప్‌కుండ్ సరస్సు ఒడ్డున వందలాది అస్థిపంజరాలు... ఒకే తుఫానులో చనిపోయారని అనుకున్నాం. కానీ సీసీఎంబీ హైదరాబాద్, హార్వర్డ్, పెన్ స్టేట్ ల్యాబ్‌ల పరిశోధన మొత్తం కథనే మార్చేసింది.","ముప్పై ఎనిమిది మంది డీఎన్ఏ, రేడియో కార్బన్ తేదీలు, ఆహారపు గుర్తులు: మూడు గుంపులు, వెయ్యేళ్ళ తేడా ఉన్న రెండు కాలాలు, గ్రీసు-క్రీట్ లక్షణాలున్న ఒక రహస్య గుంపు, నందాదేవి జానపద కథ... అన్నీ ఆధారాలతో.","The skeletons of Roopkund (Skeleton Lake) in the Indian Himalaya were long thought to be one group killed in a single storm. A 2019 Nature Communications study (Harney et al.; CCMB Hyderabad, Harvard, Penn State and others) sequenced 38 genomes and found three groups who died about 1,000 years apart, including 14 people with eastern Mediterranean ancestry whose reason for being there is still unknown. Sources: Nature Communications 10:3670; Max Planck Institute press release; National Geographic (2019); Penn State news (2019)."],
     "tags":["Roopkund","Skeleton Lake","Roopkund Lake mystery","Roopkund DNA","Nanda Devi Raj Jat","Himalaya mystery","Uttarakhand","ancient DNA India","Telugu documentary","Telugu facts","CCMB Hyderabad","Mediterranean Himalaya","radiocarbon dating","Indian history mystery","Telugu history"],
     "chapters":CHAPTERS,
     "sources":[{"title":"Harney et al., Ancient DNA from the skeletons of Roopkund Lake reveals Mediterranean migrants in India, Nature Communications 10:3670 (2019)","url":N},
                {"title":"Max Planck Institute: Biomolecular analyses of Roopkund skeletons (2019)","url":MPI},
                {"title":"National Geographic: DNA study deepens mystery of lake full of skeletons (2019)","url":NG},
                {"title":"Penn State: The Secrets of Skeleton Lake (2019)","url":PSU},
                {"title":"The Tribune: Roopkund's skeletal tales (2009)","url":TRI}],
     "comment":"రూప్‌కుండ్‌లో ఆ గ్రీకు గుంపు ఎందుకు వచ్చి ఉంటుందని మీ అభిప్రాయం?",
     "music":"warm_mystery_piano",
     "characters":{},
     "claims":CLAIMS,
     "beats":BEATS,
     "shorts":[sh("ఆ ప్రాంతంలో ఒక పాత కథ","అందుకే యాత్రికులు","నందాదేవి కోపం కథ | The legend of Roopkund"),
               sh("ఈ ప్రశ్నకు జవాబు","కాబట్టి ఒకే సంఘటన","ఒకే విపత్తు కాదు... రెండు! | Two events, 1000 years apart"),
               sh("రెండో గుంపులో","సైనికుల గుంపు అయితే","హిమాలయాల్లో గ్రీకు DNA?! | Greek DNA in the Himalaya"),
               sh("ఇప్పుడు అసలు పెద్ద రహస్యం","మరి వాళ్ళు ఎవరు","ఆ 14 మంది ఎవరు? | Who were the 14?")],
    }
    json.dump(board,open(out,"w"),ensure_ascii=False,indent=1)
    print("beats",len(BEATS),"words",narr_words(BEATS),"clips",sum(1 for b in BEATS for s in b.get("shots",[]) if "clip" in s))
