#!/usr/bin/env python3
"""Daily learning run: IG media + account, Facebook per post, cross-platform view.
Usage: python3 scripts/learn_daily.py <insights.json> <boost_status.json> <platforms.json> <date>
Writes learnings/data/<date>-media.csv, -account.csv, -facebook.csv, -cross.csv."""
import json, sys, csv, datetime, statistics, re, glob, os

ins_f, boost_f, plat_f, day = sys.argv[1:5]
I = json.load(open(ins_f)); ins = I["result"]; boost = json.load(open(boost_f))["result"]; plat = json.load(open(plat_f))["result"]
now = datetime.datetime.strptime(I["ran_at"][:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=datetime.timezone.utc)

# Join table from log.md, keyed by IG media id (surviving copy; trial twins replaced deleted mains on 18 Nov).
M = {
 "18341456980274380": dict(key="2026-11-16-delhi", title="Why Delhi has no skyscrapers", fmt="reel", hook="1 contradiction", story="city mystery", look="A Newsroom Red", voice="Jessa", shot="photoreal AI event", geo="India", length_s=57.05, slot="midday", trial="no", followcard="no", send="city friends in NCR"),
 "18131037979847506": dict(key="2026-11-16-noida", title="Noida twin towers blown up", fmt="reel", hook="1 contradiction + stakes", story="real case timeline", look="A Newsroom Red", voice="Tara", shot="photoreal AI event", geo="India", length_s=54.6, slot="evening", trial="no", followcard="no", send="friend buying a flat in NCR"),
 "18086326760340689": dict(key="2026-11-17-midday", title="Japan houses lose value (trial)", fmt="reel", hook="1 contradiction", story="counterintuitive economics", look="F Tokyo Neutral", voice="Jessa", shot="split frame AI", geo="global", length_s=53.1, slot="midday", trial="yes", followcard="no", send="friend who says property always goes up"),
 "18455422555132731": dict(key="2026-11-17-evening", title="Burj Khalifa on sand", fmt="reel", hook="1 contradiction", story="how it works (engineering)", look="E Blueprint", voice="George", shot="line art cutaway", geo="global", length_s=47.6, slot="evening", trial="no", followcard="no", send="friend who has been to Dubai"),
 "18508881529100400": dict(key="2026-11-18-midday", title="Steel rods on Indian roofs (trial)", fmt="reel", hook="24 why does X look like this", story="weird / hidden in plain sight", look="C Midnight Gold", voice="Tara", shot="real photo, bright rooftops", geo="India", length_s=52.0, slot="midday", trial="yes", followcard="no", send="family WhatsApp group"),
 "17995953015110577": dict(key="2026-11-18-evening", title="Jakarta sinking, new capital", fmt="reel", hook="10 visual shock", story="visual shock with a decision", look="T TrueYards Brand", voice="Jessa", shot="impossible-real AI", geo="global", length_s=55.0, slot="evening", trial="no", followcard="yes", send="friend who follows climate news"),
 "18111012790950337": dict(key="2026-11-15-evening", title="Untitled reel 15 Nov (unlogged)", fmt="reel", hook="unlogged", story="unlogged", look="", voice="", shot="", geo="", length_s=None, slot="evening", trial="no", followcard="no", send=""),
 "17897931087682587": dict(key="2026-11-14-reel", title="Rs 50 lakh loan costs Rs 1.04 crore", fmt="reel", hook="2 number slam", story="money maths", look="bone/red 3D", voice="", shot="3D render", geo="India", length_s=24.0, slot="evening", trial="no", followcard="no", send=""),
 "18178380412407784": dict(key="2026-11-19-midday", title="Why Jaipur is pink (trial)", fmt="reel", hook="14 story cold open", story="history with a property twist", look="B Emerald Doc", voice="George", shot="impossible-real AI", geo="India", length_s=54.1, slot="midday", trial="yes", followcard="yes", send="anyone who has been to Jaipur; family group"),
 "18228143677338500": dict(key="2026-11-19-evening", title="Mumbai Rs 1,300 rent flat (trial)", fmt="reel", hook="2 number slam", story="money maths (real case with a twist)", look="T TrueYards Brand", voice="Tara", shot="render (photoreal AI)", geo="India", length_s=48.5, slot="evening", trial="yes", followcard="yes", send="friend who rents in Mumbai"),
 "17918934828546266": dict(key="2026-11-19-carousel", title="Property prices never fall? carousel", fmt="carousel", hook="5 myth bust + 2 number slam", story="myth bust with data cards", look="T TrueYards Brand light", geo="global + India"),
 "17915522373487439": dict(key="2026-11-20-midday", title="SC shields stalled-project buyers (trial)", fmt="reel", hook="1 contradiction on an object (news)", story="news explained", look="A Newsroom Red", voice="Jessa", shot="photoreal AI stalled tower", geo="India", length_s=55.0, slot="midday", trial="yes", followcard="yes", send="anyone paying EMI on an under-construction flat"),
 "18615292321064108": dict(key="2026-11-20-evening", title="Kerala locked empty houses (trial)", fmt="reel", hook="1 contradiction", story="mystery (India)", look="T TrueYards Brand", voice="George", shot="photoreal AI bright house", geo="India", length_s=52.1, slot="evening", trial="yes", followcard="yes", send="every Malayali, Gulf families"),
 "17919760626494721": dict(key="2026-11-20-carousel", title="Start here carousel (to pin)", fmt="carousel", hook="24 why does X look like this (list)", story="index / promise", look="T TrueYards Brand light", geo="India"),
 "17940674607125722": dict(key="2026-11-21-midday", title="Hong Kong homes smaller than parking (trial)", fmt="reel", hook="1 contradiction (full-frame motion open, X14)", story="global comparison", look="F Tokyo Neutral", voice="Jessa", shot="full-frame motion, bright AI", geo="global", length_s=51.4, slot="midday", trial="yes", followcard="yes", send="friend who says their flat is tiny"),
 "18140554237642623": dict(key="2026-11-21-evening", title="Aangan courtyard hole in the middle (trial)", fmt="reel", hook="1 contradiction (full-frame motion open, D41)", story="engineering marvel (low-tech climate)", look="T TrueYards Brand", voice="Tara", shot="full-frame motion push-in, bright AI", geo="India", length_s=46.6, slot="evening", trial="yes", followcard="yes", send="family WhatsApp group"),
 "17954408460050031": dict(key="2026-11-22-midday", title="Shani Shingnapur no front doors (trial)", fmt="reel", hook="24 why does X look like this", story="real case / weird hidden in plain sight", look="B Emerald Doc", voice="George", shot="full-frame motion push-in, bright AI", geo="India", length_s=56.0, slot="midday", trial="yes", followcard="voiced outro (X15)", send="family WhatsApp group"),
 "18131749264842833": dict(key="2026-11-22-carousel-reel", title="Carpet vs super built-up area (trial)", fmt="reel", hook="1 contradiction on a bright object", story="myth bust / money maths", look="F Tokyo Neutral", voice="Jessa", shot="full-frame motion push-in, bright AI", geo="India", length_s=59.0, slot="afternoon", trial="yes", followcard="silent card (X15)", send="friend buying a flat"),
 "17920086021259928": dict(key="2026-11-22-evening", title="Bengaluru bus station was a lake (trial)", fmt="reel", hook="1 contradiction on a famous place", story="history (land before the city)", look="T TrueYards Brand", voice="Tara", shot="full-frame motion push-in, impossible-real AI", geo="India", length_s=59.6, slot="evening", trial="yes", followcard="voiced outro (X15)", send="every Bengalurean"),
 "18084884045431961": dict(key="2026-11-23-carousel", title="Rs 1 crore flat costs Rs 1.14 crore carousel", fmt="carousel", hook="2 number slam + checklist", story="money maths / hidden costs", look="T TrueYards Brand light", geo="India"),
 "17916533091559974": dict(key="2026-11-23-evening", title="Steinway Tower 435 m tall 18 m wide", fmt="reel", hook="23 scale awe", story="engineering marvel (global, Indian framing)", look="T TrueYards Brand", voice="George", shot="full-frame tilt up, impossible-real AI", geo="global", length_s=51.9, slot="evening", trial="no", followcard="silent card (X15)", send="friend into architecture; anyone who has been to New York"),
 "18038784548709035": dict(key="2026-11-24-midday", title="Chandigarh no Sector 13", fmt="reel", hook="1 contradiction on a famous place", story="mystery (India)", look="B Emerald Doc", voice="George", shot="impossible-real AI, planned grid", geo="India", length_s=50.4, slot="midday", trial="no", followcard="voiced outro (X15)", send="anyone from Chandigarh, Mohali or Panchkula"),
 "17970572490219322": dict(key="2026-11-24-carousel", title="Mumbai flats with no OC, families left", fmt="reel", hook="1 contradiction", story="real case told as a myth bust", look="A Newsroom Red", voice="Tara", shot="impossible-real AI tower", geo="India", length_s=44.8, slot="afternoon", trial="no", followcard="silent card (X15)", send="anyone about to take possession of a flat"),
 "18114493301598863": dict(key="2026-11-24-evening", title="Every Indian balcony has an iron grill", fmt="reel", hook="24 why does X look like this", story="weird / hidden in plain sight", look="T TrueYards Brand", voice="Jessa", shot="impossible-real AI birdcage block", geo="India", length_s=51.2, slot="evening", trial="no", followcard="voiced outro (X15)", send="family WhatsApp group"),
 "18406492459202075": dict(key="2026-11-25-midday", title="Flat or plot? What you really own", fmt="reel", hook="16 versus into 1 contradiction", story="myth bust (family debate), X19 shares", look="F Tokyo Neutral", voice="Tara", shot="impossible-real AI tower lifted off plot", geo="India", length_s=43.6, slot="midday", trial="no", followcard="silent card (X15)", send="family member who wants a plot"),
 "18488610967114054": dict(key="2026-11-25-carousel", title="Getting your keys? 7 checks carousel", fmt="carousel", hook="4 stakes + 26 countdown", story="checklist / buyer protection", look="T TrueYards Brand light", geo="India"),
 "18034638014683408": dict(key="2026-11-25-evening", title="Ahmedabad pols escape routes", fmt="reel", hook="1 contradiction on a famous place", story="history (famous old city), X19 control", look="T TrueYards Brand", voice="Jessa", shot="photoreal AI of a real place, push down lane", geo="India", length_s=51.6, slot="evening", trial="no", followcard="voiced outro (X15)", send="every Amdavadi"),
 "18136597870808638": dict(key="2026-11-26-midday", title="Gold or property family fight", fmt="reel", hook="1 contradiction (family argument)", story="money maths, X19 shares", look="C Midnight Gold", voice="Tara", shot="photoreal AI gold and balconies", geo="India", length_s=50.8, slot="midday", trial="no", followcard="silent card (X15)", send="the uncle who says property never falls"),
 "18125641003737710": dict(key="2026-11-26-evening", title="Why India looks like this #1 Dharavi", fmt="reel", hook="24 why does X look like this", story="visual shock into redevelopment maths, X19 control", look="B Emerald Doc", voice="Jessa", shot="bright full-frame aerial, real place", geo="India", length_s=50.9, slot="evening", trial="no", followcard="voiced outro (X15)", send="every Mumbaikar"),
 "17954290689055853": dict(key="2026-11-27-evening", title="Why India looks like this #4 Mumbai refuge floor", fmt="reel", hook="1 contradiction", story="building feature seen from the street + the rule", look="A Newsroom Red", voice="Jessa", shot="photoreal AI tower, open floor", geo="India", length_s=44.1, slot="evening", trial="no", followcard="silent card (X15)", send="friend living in a Mumbai tower", lang="English"),
 "18121018753791267": dict(key="2026-11-27-carousel", title="Why India looks like this #3 shop downstairs carousel", fmt="carousel", hook="24 why does X look like this", story="street feature + the rule", look="cream editorial", geo="India"),
 "18105852527384261": dict(key="2026-11-27-midday", title="Why India looks like this #2 Mumbai black tops", fmt="reel", hook="24 why does X look like this", story="weird / hidden in plain sight, X19 shares", look="T TrueYards Brand", voice="Tara", shot="photoreal AI old buildings", geo="India", length_s=50.8, slot="midday", trial="no", followcard="voiced outro (X15)", send="your society secretary", lang="Hinglish"),
 "18130011136896642": dict(key="2026-11-28-midday", title="Why India looks like this #5 half-built towers", fmt="reel", hook="24 why does X look like this", story="real case (stalled projects), X19 shares", look="B Emerald Doc", voice="Tara", shot="photoreal AI half-built tower", geo="India", length_s=52.1, slot="midday", trial="no", followcard="voiced outro (X15)", send="anyone paying EMI on an under-construction flat", lang="Hinglish"),
 "18122690687078585": dict(key="2026-11-28-carousel", title="Why India looks like this #6 Civil Lines carousel", fmt="carousel", hook="24 why does X look like this", story="city layout history", look="cream editorial", geo="India"),
 "18184576609449897": dict(key="2026-11-28-evening", title="Why India looks like this #7 poles buried in wires", fmt="reel", hook="24 why does X look like this (big text frame 0, D73)", story="weird / hidden in plain sight (everyday infrastructure)", look="E Blueprint", voice="Jessa", shot="photoreal AI wire tangle", geo="India", length_s=46.6, slot="evening", trial="no", followcard="silent card (X15)", send="city friend who complains about their Wi-Fi", lang="English"),
 "18110440628193706": dict(key="2026-11-29-midday", title="Why India looks like this #8 Delhi homes never registered", fmt="reel", hook="24 why does X look like this (big text frame 0, D73)", story="history (real case framing)", look="A Newsroom Red", voice="Tara", shot="real photo Delhi street", geo="India", length_s=51.3, slot="midday", trial="no", followcard="voiced outro (X15)", send="anyone in Delhi NCR whose family home is on GPA", lang="Hinglish"),
 "18133572175692327": dict(key="2026-11-29-carousel", title="Why India looks like this #9 red oxide floors carousel", fmt="carousel", hook="24 why does X look like this", story="history of a material", look="Lime and oxide", geo="India"),
 "17920444323541872": dict(key="2026-11-29-evening", title="Why India looks like this #10 side wall never painted", fmt="reel", hook="24 why does X look like this (big text frame 0, D73)", story="myth bust (common wall rule)", look="F Tokyo Neutral", voice="Jessa", shot="real photo Delhi lane + drawn diagram", geo="India", length_s=42.0, slot="evening", trial="no", followcard="silent card (X15)", send="family WhatsApp group; anyone building on a small plot", lang="English"),
 "18099738566652487": dict(key="", title="Forteasia project reel (exclude)", fmt="reel", exclude=True),
 "18120271354823510": dict(key="2026-11-18-carousel", title="Delhi Mumbai Expressway carousel", fmt="carousel", hook="1 contradiction + 2 number slam", story="timeline / map", look="Bone Road", geo="India"),
 "18196361215397123": dict(key="2026-11-17-carousel", title="Stamp duty by buyer carousel", fmt="carousel", hook="2 number slam + 16 versus", story="money rules", look="C Midnight Gold", geo="India"),
 "17969838036213337": dict(key="2026-11-16-pizza", title="Super built-up area, Aarav pizza", fmt="carousel", hook="story explainer", story="rules", look="H Explained to a beginner", geo="India"),
 "17919778947535616": dict(key="2026-11-16-boldtype", title="LEGAL? RERA, CC, OC", fmt="carousel", hook="18 insider words", story="rules", look="G Bold Type", geo="India"),
 "17880307479565603": dict(key="2026-11-15-carousel", title="Warehousing record (Vestian)", fmt="carousel", hook="2 number slam", story="news", look="tc", geo="India"),
 "18100287476670109": dict(key="2026-11-14-papers", title="Six papers before a plot", fmt="carousel", hook="4 stakes", story="rules", look="tb", geo="India"),
 "18106043462027996": dict(key="2026-11-14-carpet", title="1,200 sq ft flat really 800", fmt="carousel", hook="1 contradiction", story="rules", look="", geo="India"),
 "18158384272551325": dict(key="2026-11-30-midday", title="Why India looks like this #11 no floor 13", fmt="reel", hook="1 contradiction (big text frame 0, D73)", story="weird / hidden in plain sight", look="T TrueYards Brand", voice="Tara", shot="impossible-real AI tower", geo="India", length_s=44.0, slot="midday", trial="no", followcard="voiced outro (X15)", send="the uncle who refused floor 13", lang="Hinglish", series="Why India Looks Like This", face="faceless"),
 "18138765950508031": dict(key="2026-11-30-carousel", title="Why India looks like this #12 mumty carousel", fmt="carousel", hook="24 why does X look like this", story="rules behind a rooftop shape", look="Terrace light", geo="India", series="Why India Looks Like This"),
 "18103787078094327": dict(key="2026-11-30-evening", title="Why India looks like this #13 metro pillars (avatar pilot)", fmt="reel", hook="1 contradiction (big text frame 0)", story="infrastructure feature + cost rule", look="E Blueprint", voice="TY Rishi (avatar)", shot="avatar split + photoreal AI metro", geo="India", length_s=48.8, slot="evening", trial="no", followcard="voiced outro (Hinglish)", send="", lang="light Hinglish", series="Why India Looks Like This", face="avatar"),
 "18144184780719940": dict(key="2026-12-01-morning", title="Before You Sign #1 30% of your flat doesn't exist", fmt="reel", hook="2 number slam / stake claim (D89)", story="buyer check (money maths)", look="T TrueYards Brand", voice="TY Rishi (avatar)", shot="avatar + AI visual", geo="India", length_s=57.4, slot="morning", trial="no", followcard="voiced outro + animated card (D89)", send="anyone buying a flat", lang="English", series="Before You Sign", face="avatar"),
 "17959700913279221": dict(key="2026-12-01-midday", title="Hidden Maps #1 Mumbai was 7 islands", fmt="reel", hook="impossible fact / time jump", story="history (land before the city)", look="D Archive Sepia", voice="Tara", shot="real photo Marine Drive + maps", geo="India", length_s=51.8, slot="midday", trial="no", followcard="voiced outro (D89)", send="friend who thinks Mumbai was always one city", lang="English", series="India's Hidden Maps", face="faceless"),
 "18103773365554314": dict(key="2026-12-01-evening", title="Why India looks like this #14 speed breaker", fmt="reel", hook="personal claim (your car isn't the problem)", story="everyday object + the rule", look="B Emerald Doc", voice="TY Rishi (avatar)", shot="avatar + AI visual", geo="India", length_s=50.8, slot="evening", trial="no", followcard="voiced outro (D89)", send="friend who drives in the city", lang="English", series="Why India Looks Like This", face="avatar"),
 "17918310243502114": dict(key="2026-12-02-morning", title="Before You Sign #2 got the keys, not legal yet", fmt="reel", hook="personal/alarming (your document is lying)", story="buyer check (legal paper)", look="T TrueYards Brand", voice="TY Rishi (avatar)", shot="avatar + AI visual", geo="India", length_s=48.4, slot="morning", trial="no", followcard="voiced outro (D89)", send="friend waiting for possession", lang="English", series="Before You Sign", face="avatar"),
 "18151204279571019": dict(key="2026-12-02-midday", title="Hidden Maps #2 Connaught Place jackal jungle", fmt="reel", hook="impossible fact / time jump", story="history with an anomaly", look="D Archive Sepia", voice="Jessa", shot="impossible-real AI", geo="India", length_s=49.7, slot="midday", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="India's Hidden Maps", face="faceless"),
 "18124949989945416": dict(key="2026-12-02-evening", title="Why India looks like this #15 Delhi houses stop at 4 floors", fmt="reel", hook="hidden rule behind something everyone sees", story="weird / hidden in plain sight (building rule)", look="T TrueYards Brand", voice="TY Rishi (avatar)", shot="photo (Gemini Pro street)", geo="India", length_s=53.5, slot="evening", trial="no", followcard="voiced outro (D89)", send="friend buying a builder floor in Delhi", lang="English", series="Why India Looks Like This", face="avatar", noai="yes"),
 "18079688966755042": dict(key="2026-12-03-morning", title="Before You Sign #3 MahaRERA QR real deadline", fmt="reel", hook="personal/alarming", story="everyday thing + buyer check (D99)", look="T TrueYards Brand", voice="TY Rishi (avatar)", shot="split, real street + ad", geo="India", length_s=43.4, slot="morning", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="Before You Sign", face="avatar", noai="yes"),
 "18487368388112399": dict(key="2026-12-03-midday", title="Hidden Maps #3 Hussain Sagar swallowed a Buddha", fmt="reel", hook="impossible fact / time jump", story="mystery plus time jump", look="B Emerald Doc", voice="Tara", shot="real photo", geo="India", length_s=47.2, slot="midday", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="India's Hidden Maps", face="faceless", noai="yes"),
 "18120955004017892": dict(key="2026-12-03-evening", title="Why India looks like this #16 black rooftop tanks", fmt="reel", hook="impossible fact with a real number", story="weird / hidden in plain sight (infrastructure)", look="E Blueprint", voice="TY Rishi (voice only, faceless fallback)", shot="real photo rooftops", geo="India", length_s=39.5, slot="evening", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="Why India Looks Like This", face="faceless (voice only)", noai="yes"),
 "18115755674184886": dict(key="2026-12-04-morning", title="Before You Sign #4 builder can't sell parking", fmt="reel", hook="hidden rule / personal", story="everyday thing + buyer check (D99)", look="T TrueYards Brand", voice="TY Rishi (avatar)", shot="split, bright stilt parking", geo="India", length_s=42.3, slot="morning", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="Before You Sign", face="avatar", noai="yes"),
 "18048777143899410": dict(key="2026-12-04-evening", title="Why India Looks Like This #17 two tolls within 60 km", fmt="reel", hook="hidden rule / personal", story="hidden rule behind something everyone sees (road)", look="A Newsroom Red", voice="TY Rishi (avatar)", shot="split, bright toll plaza", geo="India", length_s=43.0, slot="evening", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="Why India Looks Like This", face="avatar", noai="yes"),
 "18112076758959348": dict(key="2026-12-04-midday", title="India's Hidden Maps #4 Salt Lake pumped out of a river", fmt="reel", hook="impossible fact with a real number", story="city history with a surprising past", look="D Archive Sepia", voice="Jessa", shot="", geo="India", length_s=None, slot="midday", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="India's Hidden Maps", face="faceless", noai="yes"),
 "17872965783659936": dict(key="2026-12-05-morning", title="Property News #1 RBI repo EMI rise (repost)", fmt="reel", hook="stake claim / number", story="news: money impact", look="", voice="Tara (faceless)", shot="", geo="India", length_s=50.8, slot="morning", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="Property News", face="faceless", noai="yes"),
 "18109850360526250": dict(key="2026-12-05-midday", title="India's Hidden Maps #5 harbour wall built Marina Beach", fmt="reel", hook="impossible fact on a famous place", story="history with an anomaly", look="T TrueYards Brand", voice="Tara", shot="render (breakwater aerial)", geo="India", length_s=45.1, slot="midday", trial="no", followcard="voiced outro (D89)", send="friend who walks on the Marina every evening", lang="English", series="India's Hidden Maps", face="faceless", noai="yes"),
 "18123038198052975": dict(key="2026-12-05-evening", title="Why India Looks Like This #18 75 cm chajja ledge", fmt="reel", hook="hidden rule behind something everyone sees", story="why does X look like this (building feature + rule)", look="B Emerald Doc", voice="TY Rishi (avatar)", shot="split, bright facade", geo="India", length_s=42.1, slot="evening", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="Why India Looks Like This", face="avatar", noai="yes"),
 "18315811219305053": dict(key="2026-12-06-morning", title="Before You Sign #5 park view costs Rs 4.5 lakh (PLC)", fmt="reel", hook="money you lose without knowing", story="money maths + buyer check (D99)", look="F Tokyo Neutral", voice="TY Rishi (avatar)", shot="render (tower over a park)", geo="India", length_s=43.2, slot="morning", trial="no", followcard="voiced outro (D89)", send="friend choosing between two flats", lang="English", series="Before You Sign", face="avatar", noai="yes"),
 "17875547904646235": dict(key="2026-12-06-midday", title="India's Hidden Maps #6 Pondicherry canal split by colour", fmt="reel", hook="impossible fact on a famous place", story="history with an anomaly", look="D Archive Sepia", voice="Tara", shot="render (aerial of split town)", geo="India", length_s=46.1, slot="midday", trial="no", followcard="voiced outro (D89)", send="friend planning a Pondy trip", lang="English", series="India's Hidden Maps", face="faceless", noai="yes"),
 "18125822098966728": dict(key="2026-12-06-evening", title="Why India Looks Like This #19 colony gate must stay open", fmt="reel", hook="hidden rule behind something everyone sees", story="why does X look like this (street rule), D99 control", look="A Newsroom Red", voice="TY Rishi (avatar)", shot="Gemini 3 Pro gate image", geo="India", length_s=43.0, slot="evening", trial="no", followcard="voiced outro (D89)", send="friend who runs your RWA group", lang="English", series="Why India Looks Like This", face="avatar", noai="yes"),
 "18144364183624035": dict(key="2026-12-07-morning", title="Before You Sign #6 generator bill can triple (D115 craft)", fmt="reel", hook="money you lose without knowing", story="trivia hook + money comparison (D99)", look="E Blueprint", voice="TY Rishi (avatar)", shot="render (tower with generator)", geo="India", length_s=42.7, slot="morning", trial="no", followcard="voiced outro (D89)", send="friend moving into a new society", lang="English", series="Before You Sign", face="avatar", noai="yes"),
 "18139962421811496": dict(key="2026-12-07-midday", title="India's Hidden Maps #7 royal capital under Tehri lake", fmt="reel", hook="impossible fact on a real place", story="history with an anomaly (town erased by a megaproject)", look="B Emerald Doc", voice="Jessa", shot="impossible-real (drowned town)", geo="India", length_s=47.0, slot="midday", trial="no", followcard="voiced outro (D89)", send="friend planning a trip to the hills", lang="English", series="India's Hidden Maps", face="faceless", noai="yes", craft="D115"),
 "18221424775360559": dict(key="2026-12-09-morning", title="Before You Sign #7 homes in the wife's name, Rs 2 lakh cheaper", fmt="reel", hook="hidden rule plus money proof", story="trivia hook + money comparison (D99)", look="bright illustration", voice="TY Rishi (avatar)", shot="render (front door nameplate)", geo="India", length_s=41.6, slot="morning", trial="no", followcard="voiced outro (D89)", send="couple buying their first home", lang="English", series="Before You Sign", face="avatar", noai="yes", craft="D115"),
 "18134207269928352": dict(key="2026-12-09-midday", title="India's Hidden Maps #8 Kolkata Maidan cleared for cannons", fmt="reel", hook="impossible fact on a famous place", story="history with an anomaly (park was a firing range)", look="D Archive Sepia", voice="Tara", shot="impossible-real (Maidan cannons)", geo="India", length_s=45.6, slot="midday", trial="no", followcard="voiced outro (D89)", send="friend who walks on the Maidan", lang="English", series="India's Hidden Maps", face="faceless", noai="yes", craft="D115"),
 "18123638866785944": dict(key="2026-12-09-evening", title="Why India Looks Like This #20 Indore removed 1,400 dustbins", fmt="reel", hook="hidden rule behind something everyone sees", story="why does X look like this (civic rule), D99 control", look="F Tokyo Neutral", voice="TY Rishi (avatar)", shot="split, street bins", geo="India", length_s=43.7, slot="evening", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="Why India Looks Like This", face="avatar", noai="yes", craft="D115"),
 "17922581415538776": dict(key="2026-12-10-morning", title="Before You Sign #8 top floor is not the roof", fmt="reel", hook="story-first buyer case", story="buyer case first, check as payoff (D95)", look="B Emerald Doc", voice="TY Rishi (avatar)", shot="real photo, Old Delhi rooftops", geo="India", length_s=40.9, slot="morning", trial="no", followcard="voiced outro (D89)", send="", lang="English", series="Before You Sign", face="avatar", noai="yes", craft="D115"),
 "17909588931350357": dict(key="2026-12-11-midday", title="India's Hidden Maps #10 Gurugram towers on 100 villages' fields", fmt="reel", hook="impossible fact with a number on a famous place", story="hidden in plain sight / land history", look="C Midnight Gold", voice="Tara", shot="real photo Gurugram daylight", geo="India", length_s=46.0, slot="midday", trial="no", followcard="voiced outro (D89)", send="friend who works in a Gurugram glass tower", series="India's Hidden Maps", face="faceless", noai="yes", craft="D115"),
 "17924785398454949": dict(key="2026-12-11-evening", title="Why India Looks Like This #22 kitchen balcony not counted", fmt="reel", hook="hidden rule behind something everyone sees", story="weird / hidden in plain sight (building rule)", look="F Tokyo Neutral", voice="TY Rishi (avatar)", shot="real photo balcony building", geo="India", length_s=39.9, slot="evening", trial="no", followcard="voiced outro (D89)", send="friend comparing two flats by size", series="Why India Looks Like This", face="avatar", noai="yes", craft="D115"),
 "18110680517379047": dict(key="2026-12-12-morning", title="We Tested It #1 Rs 75 lakh flat costs Rs 84 lakh", fmt="reel", hook="money you lose without knowing", story="We Tested It (our own sum, money maths)", look="E Blueprint", voice="TY Rishi (avatar)", shot="real photo tower, price flip", geo="India", length_s=44.2, slot="morning", trial="no", followcard="voiced outro (D89)", send="friend who budgeted only the price", series="We Tested It", face="avatar", noai="yes", craft="D115"),
 "18135094069844729": dict(key="2026-12-12-midday", title="India's Hidden Maps #11 Lavasa hill city bankrupt 8 years", fmt="reel", hook="impossible fact with a number on a real place", story="failed project / land history", look="B Emerald Doc", voice="Jessa", shot="photoreal AI hill town", geo="India", length_s=50.0, slot="midday", trial="no", followcard="voiced outro", send="friend who wanted a hill home", lang="English", series="India's Hidden Maps", face="faceless", noai="yes", craft="D115"),
 "18610661902069773": dict(key="2026-12-12-evening", title="Why India Looks Like This #23 railway quarters same everywhere", fmt="reel", hook="hidden rule behind something everyone sees", story="weird / hidden in plain sight (building types rule)", look="T TrueYards Brand", voice="TY Rishi (avatar)", shot="split, real photo quarters", geo="India", length_s=42.9, slot="evening", trial="no", followcard="silent card", send="anyone who grew up in railway quarters", lang="English", series="Why India Looks Like This", face="avatar", noai="yes", craft="D115"),
 "18158208373527296": dict(key="2026-12-13-morning", title="How They Built It #1 Jamshedpur city with no municipality", fmt="reel", hook="impossible fact with a number on a real place", story="founder / city-building history", look="D Archive Sepia", voice="TY Rishi (avatar)", shot="split, archive photo", geo="India", length_s=45.0, slot="morning", trial="no", followcard="silent card", send="anyone from Jamshedpur", lang="English", series="How They Built It", face="avatar", noai="yes", craft="D115"),
 "17914247517670492": dict(key="2026-12-13-midday", title="India's Hidden Maps #12 Goa painting your house was law", fmt="reel", hook="hidden rule behind a famous look", story="hidden rule / heritage land history", look="B Emerald Doc", voice="Tara", shot="real photo Goa lane", geo="India", length_s=48.1, slot="midday", trial="no", followcard="voiced outro", send="friend planning a Goa trip", lang="English", series="India's Hidden Maps", face="faceless", noai="yes", craft="D115"),
 "17981771763166838": dict(key="2026-12-13-evening", title="Why India Looks Like This #24 airport cuts floors", fmt="reel", hook="money or safety fact to forward", story="hidden rule + court case", look="T TrueYards Brand", voice="TY Rishi (avatar)", shot="split, AI tower with banded mast", geo="India", length_s=41.1, slot="evening", trial="no", followcard="voiced outro", send="friend buying a flat near an airport", lang="English", series="Why India Looks Like This", face="avatar", noai="yes", craft="D115"),
 "17997685392062010": dict(key="2026-12-14-morning", title="Scam Alert #1 RERA number didn't save 6,500 families", fmt="reel", hook="money or safety fact to forward", story="Scam Alert (court case + 3 checks)", look="A Newsroom Red", voice="TY Rishi (avatar)", shot="split, AI demolition hero", geo="India", length_s=44.2, slot="morning", trial="no", followcard="voiced outro", send="friend paying a token this month", lang="English", series="Scam Alert", face="avatar", noai="yes", craft="D115"),
 "17899801524683379": dict(key="2026-12-14-evening", title="Billion Dollar Property #1 Antilia 27 floors as tall as 60", fmt="reel", hook="impossible fact with a number on a famous place", story="Billion Dollar Property (famous building, scale)", look="C Midnight Gold", voice="George", shot="render, hero tower + floor ruler", geo="India", length_s=49.2, slot="evening", trial="no", followcard="voiced outro", send="friend who thinks his flat is big", lang="English", series="Billion Dollar Property", face="faceless", noai="yes", craft="D115"),
 "18404935156163152": dict(key="2026-12-15-morning", title="Property Battle #1 plot vs flat, flat wins 3-2", fmt="reel", hook="contradiction with numbers", story="Property Battle (head to head, scoreboard, verdict)", look="T TrueYards Brand", voice="TY Rishi (avatar)", shot="split, AI flat tower vs plot", geo="India", length_s=45.9, slot="morning", trial="no", followcard="voiced outro", send="family group plot or flat argument", lang="English", series="Property Battle", face="avatar", noai="yes", craft="D115"),
 "18191935498423196": dict(key="2026-12-16-morning", title="Infrastructure Effect #1 Jewar land rose 38%, 94% plots empty", fmt="reel", hook="contradiction with two numbers", story="Infrastructure Effect (built vs planned vs proven)", look="T TrueYards Brand", voice="TY Rishi (avatar)", shot="real stock video (Pixabay), split hook", geo="India", length_s=49.6, slot="morning", trial="no", followcard="voiced outro", send="", lang="English", series="Infrastructure Effect", face="avatar", noai="yes", craft="D115"),
}

_prev = {}
for _f in sorted(glob.glob("learnings/data/2026-*-media.csv")):
    try:
        for _r in csv.DictReader(open(_f)):
            if _r.get("media_id") and _r["media_id"] not in M and _r.get("key"):
                _prev[_r["media_id"]] = dict(key=_r["key"], title=_r["title"], fmt=_r["format"], hook=_r.get("hook",""), story=_r.get("story_type",""), look=_r.get("look",""), voice=_r.get("voice",""), shot=_r.get("opening_shot",""), geo=_r.get("geo",""), length_s=float(_r["length_s"]) if _r.get("length_s") else None, slot=_r.get("slot",""), series=_r.get("series") or None, face=_r.get("face") or None, noai=_r.get("no_ai_line","no"), craft=_r.get("craft") or None, exclude=_r.get("exclude")=="yes")
    except Exception: pass
for _k, _v in _prev.items():
    M[_k] = {k: v for k, v in _v.items() if v is not None}
boosted = {}
for a in boost.get("ads", {}).get("data", []):
    mid = (a.get("creative") or {}).get("source_instagram_media_id")
    if mid: boosted.setdefault(mid, []).append(a["name"])

acct = ins["instagram_account"]; followers_now = acct["profile"]["followers_count"]
rows = []
for m in ins["instagram_media"]:
    i = m["insights"]; meta = M.get(m["id"], dict(key="", title=(m.get("caption") or "")[:50], fmt=m["media_product_type"].lower()))
    ts = datetime.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z"); age = (now - ts).total_seconds() / 3600
    reach = i.get("reach") or 0
    per = lambda v: round(1000 * v / reach, 2) if reach and v is not None else ""
    L = meta.get("length_s"); aw = i.get("ig_reels_avg_watch_time")
    fol = i.get("follows"); pv = i.get("profile_visits")
    rows.append(dict(media_id=m["id"], key=meta.get("key", ""), date_utc=m["timestamp"][:16], age_h=round(age, 1), final="yes" if age >= 72 else "no",
        boosted="yes" if m["id"] in boosted else "no", exclude="yes" if meta.get("exclude") else "no", trial=meta.get("trial", ""),
        title=meta["title"], format=meta.get("fmt"), hook=meta.get("hook", ""), story_type=meta.get("story", ""), look=meta.get("look", ""),
        voice=meta.get("voice", ""), opening_shot=meta.get("shot", ""), geo=meta.get("geo", ""), language=meta.get("lang", "English"), length_s=L or "",
        series=meta.get("series", "Why India Looks Like This" if "Why India looks like this" in meta.get("title","") else "pre-series"), face=meta.get("face", "faceless" if meta.get("fmt")=="reel" else ""), slot=meta.get("slot", ""), follow_card=meta.get("followcard", ""), no_ai_line=meta.get("noai", "no"), craft=meta.get("craft", "D115" if meta.get("key")=="2026-12-07-morning" else ""), send_test=meta.get("send", ""),
        reach=reach, views=i.get("views"), likes=i.get("likes"), comments=i.get("comments"), shares=i.get("shares"), saves=i.get("saved"),
        follows=fol if fol is not None else "", profile_visits=pv if pv is not None else "",
        follows_per_1k_reach=round(1000 * fol / reach, 2) if fol is not None and reach else "not returned",
        profile_visits_per_1k=per(pv) if pv is not None else "not returned",
        avg_watch_s=round(aw / 1000, 1) if aw else "", skip_rate=i.get("reels_skip_rate") if i.get("reels_skip_rate") is not None else "",
        shares_per_1k=per(i.get("shares") or 0), saves_per_1k=per(i.get("saved") or 0), likes_per_1k=per(i.get("likes") or 0), comments_per_1k=per(i.get("comments") or 0),
        hold_ratio_pct=round(100 * aw / 1000 / L, 1) if L and aw else "", views_per_reach=round(i["views"] / reach, 2) if reach else ""))

org = [x for x in rows if x["exclude"] == "no"]
def pct(v, pool):
    pool = [p for p in pool if p not in ("", None)]
    return "" if v in ("", None) or not pool else round(100 * sum(1 for p in pool if p <= v) / len(pool))
for x in rows:
    pool = [y for y in org if y["format"] == x["format"]]
    for k in ("reach", "shares_per_1k", "saves_per_1k", "hold_ratio_pct", "views_per_reach", "likes_per_1k"):
        x[f"pctl_{k}"] = pct(x[k], [y[k] for y in pool])
    sk = [y["skip_rate"] for y in pool if y["skip_rate"] != ""]
    x["pctl_low_skip"] = round(100 * sum(1 for s in sk if s >= x["skip_rate"]) / len(sk)) if x["skip_rate"] != "" and sk else ""
    others = [y["reach"] for y in pool if y["media_id"] != x["media_id"]]; med = statistics.median(others) if others else 0
    flag = []
    if x["exclude"] == "yes": flag.append("excluded (Forteasia)")
    else:
        if x["boosted"] == "yes": flag.append("boosted from 18 Nov 05:14 UTC (IG post insights are organic only; ad numbers in BOOST_LOG)")
        if x["final"] == "no":
            if med and x["reach"] >= 3 * med and (x["shares_per_1k"] or 0) >= 10: flag.append("BREAKOUT")
            elif med and x["reach"] >= 3 * med: flag.append("reach breakout, sends under 1%")
            if x["format"] == "reel" and x["skip_rate"] != "" and x["skip_rate"] >= 60: flag.append("dud signal: skip 60%+")
        if x["trial"] == "yes" and x["age_h"] >= 24 and x["skip_rate"] != "" and x["skip_rate"] < 35 and (x["hold_ratio_pct"] or 0) >= 45 and 1000 * (x["shares"] or 0) / max(1, x["reach"]) >= 2:
            flag.append("STRONG TRIAL (D18)")
    x["flag"] = "; ".join(flag); x["format_median_reach_others"] = med

with open(f"learnings/data/{day}-media.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(rows[0].keys())); w.writeheader(); w.writerows(rows)

if "data" in acct.get("daily", {}):
    reach = {v["end_time"][:10]: v["value"] for v in acct["daily"]["data"][0]["values"]}
    newf = {v["end_time"][:10]: v["value"] for v in acct["daily"]["data"][1]["values"]}
else:  # Meta returned an error for account daily insights (often transient); keep the snapshot only
    print("account daily insights not returned:", str(acct.get("daily"))[:200]); reach, newf = {}, {}
with open(f"learnings/data/{day}-account.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["day_end_utc", "reach", "new_followers"])
    for d in sorted(reach): w.writerow([d, reach[d], newf.get(d, "")])
    w.writerow([f"snapshot {now.isoformat()}", "", f"followers_count={followers_now}"])

# Facebook per post
fb = ins["facebook"]; fbrows = []
for p in fb.get("posts", []):
    i = p.get("insights", {}); desc = (p.get("description") or "").split("\n")[0][:60]
    if "Rohtak" in (p.get("description") or "") or "FIT" in desc: continue
    soc = i.get("post_video_social_actions") or {}
    reac = i.get("reactions") if "reactions" in i else sum((i.get("post_video_likes_by_reaction_type") or {}).values())
    fbrows.append(dict(kind=p["kind"], id=p.get("video_id") or p["post_id"], created=p["created_time"][:16], title=desc,
        plays=i.get("fb_reels_total_plays", ""), avg_watch_s=round(i["post_video_avg_time_watched"] / 1000, 1) if i.get("post_video_avg_time_watched") else "",
        reactions=reac or 0, comments=i.get("comments", soc.get("COMMENT", 0)) or 0, shares=i.get("shares", soc.get("SHARE", 0)) or 0,
        media_views=i.get("post_media_view", ""), followers_gained=i.get("post_video_followers", "")))
with open(f"learnings/data/{day}-facebook.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(fbrows[0].keys())); w.writeheader(); w.writerows(fbrows)

# cross-platform
fbkey = {}
for r in fbrows:
    for x in rows:
        if x["key"] and abs((datetime.datetime.fromisoformat(r["created"]) - datetime.datetime.fromisoformat(x["date_utc"])).total_seconds()) < 900 and \
           ((r["kind"] == "reel") == (x["format"] == "reel")):
            fbkey[x["key"]] = r
cross = {}
for x in rows:
    if not x["key"]: continue
    c = cross.setdefault(x["key"], dict(key=x["key"], ig_media=x["media_id"], title=x["title"], format=x["format"]))
    c["ig_views"] = x["views"]; c["ig_eng"] = (x["likes"] or 0) + (x["comments"] or 0) + (x["shares"] or 0) + (x["saves"] or 0)
    r = fbkey.get(x["key"])
    if r: c["fb_views"] = r["plays"] if r["plays"] != "" else r["media_views"]; c["fb_eng"] = r["reactions"] + r["comments"] + r["shares"]
for r in plat["rows"]:
    c = cross.setdefault(r["post"], dict(key=r["post"], ig_media="", title="", format=""))
    p = r["platform"]; c[f"{p}_views"] = r["views"] or 0
    c[f"{p}_eng"] = sum((r.get(k) or 0) for k in ("likes", "comments", "shares", "saves"))
plats = ["ig", "fb", "yt", "threads", "x"]
for p in plats:
    have = [c for c in cross.values() if c.get(f"{p}_views") not in (None, "")]
    for c in have:
        v = c[f"{p}_views"] or 0; c[f"{p}_epv"] = round(c[f"{p}_eng"] / v, 4) if v else 0
    for c in have:
        c[f"{p}_epv_pct"] = pct(c[f"{p}_epv"], [d[f"{p}_epv"] for d in have]); c[f"{p}_views_pct"] = pct(c[f"{p}_views"], [d[f"{p}_views"] for d in have])
cols = ["key", "ig_media", "title", "format"] + [f"{p}_{k}" for p in plats for k in ("views", "eng", "epv", "epv_pct", "views_pct")]
with open(f"learnings/data/{day}-cross.csv", "w", newline="") as f:
    w = csv.DictWriter(f, cols, extrasaction="ignore"); w.writeheader()
    for k in sorted(cross): w.writerow(cross[k])

for x in rows:
    if x["exclude"] == "no":
        print(x["title"][:34].ljust(35), x["age_h"], x["reach"], "skip", x["skip_rate"], "hold", x["hold_ratio_pct"], "sh/1k", x["shares_per_1k"], "sv/1k", x["saves_per_1k"], "lk/1k", x["likes_per_1k"], "v/r", x["views_per_reach"], "pv", x["profile_visits"], x["flag"])
print("--- cross")
for k in sorted(cross):
    c = cross[k]; print(k, *[f"{p}:{c.get(p+'_views','')}/{c.get(p+'_eng','')} p{c.get(p+'_views_pct','')}" for p in plats])
