"""DLF ep01 v3: real footage cut every 2 to 3 s, Gemini 3 Pro heroes with smooth sub-pixel moves,
Think School style 2D graphics (gfx.html), chapters over hero images (no black screens), no burned captions."""
import json, os, sys, subprocess
from lib4k import *
import lib4k; lib4k.SEG = SEG = "/home/claude/dlf/v3/seg6"

V = "/home/claude/dlf/v3"
FORCE = "--force" in sys.argv
def M(n): return f"{MEDIA}/{n}-4k.jpg" if os.path.exists(f"{MEDIA}/{n}-4k.jpg") else f"{MEDIA}/{n}.png"
def P(n): return f"{SV}/{n}.mp4"
def PH(n): return f"{ST}/{n}.jpg"
ILL = "Illustration"

# shot kinds: ("f", clip, ss)  footage | ("s", image, move, tag) still | ("g", scene, params) graphic | ("c", [clips]) collage
# move: (z0,z1,fx0,fy0,fx1,fy1)
IN, OUT, LEFT, RIGHT, UP = (1.0, 1.09, .5, .5, .5, .5), (1.1, 1.0, .5, .5, .5, .5), (1.06, 1.06, .56, .5, .44, .5), (1.06, 1.06, .44, .5, .56, .5), (1.07, 1.07, .5, .56, .5, .44)
PLAN = {
 "s01": [("This is Gurugram", ("f", "dlf-v-aerial-night", 10), {"lower": ("TODAY", "Gurugram, Haryana")}),
         ("Glass towers", ("f", "dlf-v-timelapse", 5)), ("global companies", ("w", "dlf-w-cyber2", IN)),
         ("and some of", ("c", ["dlf-px-highway-1", "dlf-v-night", "dlf-px-metro-1"]), {"kin": {"text": "SOME OF INDIA'S MOST|*EXPENSIVE* ADDRESSES"}}), ("India.", ("f", "dlf-v4-gurugram-3", 6)),
         ("Forty years ago", ("f", "dlf-px-farm-4", 1), {"kin": {"text": "FORTY YEARS AGO,|THIS WAS *FARMLAND*"}}),
         ("Small plots", ("f", "dlf-px-farm-5", 1)), ("Dry soil", ("f", "dlf-px-farmer-3", 1)), ("A two-lane", ("f", "dlf-v4-narrowroad-3", 2)),
         ("The man who turned", ("g", "quote", {"kicker": "KP Singh's memoir, 2011", "title": "Whatever the Odds", "quote": "It was difficult to imagine anyone ever wanting to invest in a house or flats in the midst of a wilderness so far away from the heart of Delhi.", "hl": "in the midst of a wilderness", "src": "KP Singh's memoir, excerpt in Business Standard", "hl_at": 2.6})),
         ("And here is", ("f", "dlf-px-farmer-1", 1), {"kin": {"text": "HERE IS THE *STRANGE* PART"}}), ("He bought most", ("s", "dlf-i-deeds", IN, ILL)), ("without paying", ("s", "dlf-h-money-loop", RIGHT, ILL), {"kin": {"text": "BOUGHT NOW.|PAID *LATER*", "tag": ILL}}),
         ("Three thousand", ("g", "counter", {"to": 3500, "unit": "ACRES", "sub": "Land DLF gathered in Gurgaon, by its founder's account", "bar": .55, "bar_l": "ON CREDIT", "bar_r": "PAID", "bar_note": "MORE THAN HALF", "bar_at": 2.0, "eyebrow": "The bet", "src": "KP Singh in Business Standard, 22 Mar 2005"})),
         ("This is the story", ("s", "dlf-p-rapidmetro", IN, None)), ("company, banned", ("g", "map", {"state": "ban", "title": "BANNED FROM BUILDING IN DELHI", "eyebrow": "1957", "at": .2})), ("built a new city", ("f", "dlf-v-aerial-complex", 30), {"kin": {"text": "SO IT BUILT A *NEW CITY*|NEXT DOOR"}}),
         ("And what it", ("f", "dlf-v6-farmer-1", 1)), ("who buys land", ("f", "dlf-v-highway", 9))],
 "s02": [("The year is", ("w", "dlf-w-delhi1945", IN), {"lower": ("1946", "Delhi")}), ("and a year from partition", ("s", "dlf-p-refugee-train", IN, None)),
         ("A civil servant", ("s", "dlf-h-plan1946", IN, ILL)), ("lakhs of refugees", ("s", "dlf-p-refugee-trains2", LEFT, None), {"kin": {"text": "*LAKHS* OF REFUGEES"}}), ("and they will need", ("w", "dlf-w-kotla", IN), {"lower": ("1947", "Refugee camp, Delhi")}),
         ("He starts a company", ("g", "fact", {"year": "1946", "kicker": "Delhi", "text": "Delhi Land and Finance is founded. D L F.", "src": "DLF Ltd, company history"})),
         ("Its first colony", ("s", "dlf-h-colony1949", OUT, ILL), {"lower": ("1949", "Krishna Nagar, East Delhi")}), ("is finished in", ("s", "dlf-h-colonydone", IN, ILL)),
         ("Then come names", ("g", "map", {"state": "colonies", "title": "DLF'S FIRST COLONIES", "eyebrow": "1949 to about 1957", "src": "DLF company history", "step": .9})),
         ("More than twenty", ("f", "dlf-v4-delhiaerial-1", 1), {"kin": {"text": "*20+* COLONIES IN A DECADE"}}),
         ("Then, in 1957", ("w", "dlf-w-secretariat1955", IN), {"kin": {"text": "1957:|THE *RULES* CHANGE"}}), ("The Delhi Development Act", ("g", "map", {"state": "ban", "title": "1957: THE DOOR SHUTS", "eyebrow": "Delhi Development Act", "at": 1.6})),
         ("Private developers", ("s", "dlf-h-govfile1957", IN, ILL), {"kin": {"text": "PRIVATE BUILDERS:|*SHUT OUT*", "tag": ILL}}), ("Overnight", ("w", "dlf-w-olddelhi1954", IN), {"lower": ("1954", "Delhi")}), ("no Delhi left", ("w", "dlf-w-olddelhi1954b", RIGHT), {"kin": {"text": "NO DELHI LEFT|TO *DEVELOP*"}})],
 "s03": [("Enter Kushal", ("s", "dlf-i-beret", IN, ILL), {"lower": ("THE NEXT GENERATION", "Kushal Pal Singh")}), ("An army officer", ("g", "fact", {"year": "1950s", "kicker": "Indian Army", "text": "Kushal Pal Singh serves as a cavalry officer with the Deccan Horse.", "src": "DLF Ltd, company history", "type": 1.0})), ("and Raghvendra", ("s", "dlf-h-familyphoto", IN, ILL)),
         ("He leaves the army", ("s", "dlf-h-uniform1960", IN, ILL), {"lower": ("1960", "Into the family business")}),
         ("But the business", ("s", "dlf-h-battery1970", IN, ILL), {"kin": {"text": "NO LONGER *PROPERTY*", "tag": ILL}}), ("It is car batteries", ("s", "dlf-h-motors1970", IN, ILL)), ("And it is not", ("s", "dlf-h-ledger1974", IN, ILL), {"kin": {"text": "AND IT IS *NOT* GOING WELL", "tag": ILL}}),
         ("By his own account", ("s", "dlf-h-unsigned1975", IN, ILL)), ("he came within", ("s", "dlf-h-pen1975", IN, ILL), {"kin": {"text": "ONE SIGNATURE FROM|*SELLING IT ALL*", "tag": ILL}}),
         ("He did not sign", ("g", "quote", {"kicker": "Business Standard / PTI, 15 Nov 2011", "title": "He nearly sold it all", "quote": "It was January 1975. I picked up my pen to sign a share transfer form. I was about to sell all my shares in DLF.", "hl": "about to sell all my shares", "src": "KP Singh's memoir, via Business Standard", "hl_at": 1.6})),
         ("across the border", ("f", "dlf-px-farm-3", 1), {"kin": {"text": "JUST ACROSS|THE *BORDER*"}})],
 "s04": [("On the thirtieth", ("s", "dlf-h-gazette1975", IN, ILL), {"lower": ("30 JANUARY 1975", "Haryana")}),
         ("Haryana passes", ("g", "fact", {"year": "1975", "kicker": "Haryana", "text": "Haryana passes the Development and Regulation of Urban Areas Act.", "src": "Haryana Act No. 8 of 1975, PRS India", "type": 1.4})),
         ("Its stated aim", ("g", "quote", {"kicker": "Haryana Act No. 8 of 1975", "title": "The Haryana Urban Areas Act", "quote": "An Act to regulate the use of land in order to prevent ill-planned and haphazard urbanization in or around towns in the State of Haryana.", "hl": "prevent ill-planned and haphazard urbanization", "src": "Haryana Act No. 8 of 1975, PRS India", "hl_at": 1.4})),
         ("It lets private", ("g", "map", {"state": "haryana", "title": "1975: A WINDOW OPENS", "eyebrow": "Haryana Urban Areas Act"})),
         ("The window opens", ("s", "dlf-h-village1975", IN, ILL), {"lower": ("1975", "Gurgaon")}), ("Villages, small farms", ("f", "dlf-px-village-1", 1)), ("To build a city", ("f", "dlf-px-tractor-1", 1), {"kin": {"text": "THOUSANDS OF ACRES.|IN *ONE PIECE*"}}),
         ("And that land", ("f", "dlf-px-farmer-4", 1), {"kin": {"text": "HUNDREDS OF *FARMING FAMILIES*"}}), ("who do not trust", ("s", "dlf-h-wary1975", IN, ILL)), ("especially after", ("s", "dlf-h-acquisition", IN, ILL)),
         ("So the cavalry", ("s", "dlf-h-uniform", IN, ILL), {"kin": {"text": "THE OFFICER CHANGES|*UNIFORM*", "tag": ILL}}), ("He goes to the villages", ("s", "dlf-i-charpai", IN, ILL)), ("He sits with", ("s", "dlf-h-elders1975", IN, ILL)),
         ("And then he does", ("s", "dlf-h-notes1975", IN, ILL)), ("He pays one farmer", ("g", "loop", {})),
         ("In his words", ("g", "quote", {"kicker": "Business Standard, 22 Mar 2005", "title": "Building on a dream", "quote": "We bought 3,500 acres of land in Gurgaon, more than half of it on credit, without one litigation against DLF.", "hl": "more than half of it on credit", "src": "KP Singh in Business Standard", "hl_at": 2.2})),
         ("The farmers became", ("f", "dlf-v-tractor", 10), {"kin": {"text": "THE FARMERS BECAME|THE *BANK*"}}), ("Many of them", ("f", "dlf-v6-farmer-2", 1)),
         ("But buying", ("s", "dlf-h-landmap1980", IN, ILL), {"kin": {"text": "BUYING WAS THE|*EASY* PART", "tag": ILL}}), ("Getting permission", ("s", "dlf-h-filescorridor", OUT, ILL), {"kin": {"text": "PERMISSION WOULD|TAKE *YEARS*", "tag": ILL}}), ("And it nearly", ("f", "dlf-px-wheat-3", 1))],
 "s05": [("In his memoir", ("s", "dlf-h-roadside1980s", IN, ILL), {"lower": ("EARLY 1980s", "Near Gurgaon")}), ("A jeep breaks", ("s", "dlf-i-jeep", RIGHT, ILL)),
         ("Inside is", ("s", "dlf-h-jeepdoor", IN, ILL), {"kin": {"text": "INSIDE: *RAJIV GANDHI*", "kicker": "Early 1980s", "tag": ILL}}), ("Singh stops", ("s", "dlf-h-carstops", IN, ILL)),
         ("They talk", ("g", "quote", {"kicker": "KP Singh's memoir, via Business Standard, 2012", "title": "The Gandhi connection", "quote": "I decided to be frank and upfront and told him all about the existing land laws and how the odds were stacked up against private developers.", "hl": "odds were stacked up against private developers", "src": "KP Singh's memoir, excerpt in Business Standard", "hl_at": 2.4})),
         ("Singh credits", ("s", "dlf-h-handshake1980s", IN, ILL)), ("But he also", ("s", "dlf-h-hrysecretariat", IN, ILL), {"kin": {"text": "A FALLING-OUT WITH|*HARYANA*", "tag": ILL}}), ("that cost the company", ("s", "dlf-h-calendar", IN, ILL), {"kin": {"text": "YEARS OF *DELAYS*", "tag": ILL}}),
         ("Building a private", ("f", "dlf-v-construction", 5))],
 "s06": [("By the early 1990s", ("s", "dlf-i-farmland", OUT, ILL), {"lower": ("EARLY 1990s", "Gurgaon")}), ("even offering", ("s", "dlf-h-bus1990s", IN, ILL), {"kin": {"text": "*FREE* BUSES TO SEE THE SITE", "tag": ILL}}),
         ("But a city", ("f", "dlf-px-constr-3", 1)), ("It needs jobs", ("f", "dlf-v4-gurugram-5", 1), {"kin": {"text": "A CITY NEEDS *JOBS*"}}),
         ("In 1991", ("g", "fact", {"year": "1991", "kicker": "India", "text": "India opens up its economy.", "src": "Government of India, 1991 reforms", "type": .8})),
         ("And American companies", ("s", "dlf-i-office90s", IN, ILL), {"kin": {"text": "THE WORLD'S *BACK OFFICE*", "tag": ILL}}),
         ("In 1997", ("g", "quote", {"kicker": "Business Today", "title": "The world's back office", "quote": "GE Capital International Services formally started its operations in Gurgaon in 1997.", "hl": "started its operations in Gurgaon in 1997", "src": "Business Today", "hl_at": 1.6})),
         ("K P Singh has", ("s", "dlf-h-boardroom1990s", IN, ILL)), ("he persuaded", ("w", "dlf-w-cybergreen2007", IN), {"lower": ("2007", "Gurgaon offices")}),
         ("One big name", ("f", "dlf-v-callcentre", 3), {"kin": {"text": "ONE BIG NAME|CHANGES *EVERYTHING*"}}), ("Other multinationals", ("f", "dlf-v-typing", 2)),
         ("D L F builds", ("s", "dlf-p-cybercity", IN, None), {"lower": ("DLF CYBER CITY", "Gurugram")}), ("and keeps many", ("s", "dlf-p-cyberhub", LEFT, None), {"kin": {"text": "BUILD IT. *KEEP* IT.|RENT IT OUT."}}),
         ("In 2003", ("s", "dlf-p-cybercity-view", IN, None), {"lower": ("2003", "DLF Cyber City opens")}), ("Gurgaon gets", ("w", "dlf-w-gnight", IN), {"kin": {"text": "THE *MILLENNIUM* CITY"}}),
         ("The city's population", ("w", "dlf-w-gpanorama", RIGHT)), ("from about one", ("g", "chart", {}))],
 "s07": [("June 2007", ("s", "dlf-p-bse", IN, None), {"lower": ("JUNE 2007", "Mumbai")}), ("Its I P O raises", ("g", "counter", {"pre": "₹", "to": 9187, "unit": "CRORE", "sub": "Raised in DLF's IPO, India's largest at the time", "eyebrow": "June 2007", "src": "Business Standard; FinanceAsia, 16 Jun 2007"})),
         ("the biggest I P O", ("s", "dlf-h-tickercrowd", IN, ILL), {"kin": {"text": "INDIA'S *BIGGEST* IPO", "kicker": "At the time", "tag": ILL}}),
         ("The Singh family", ("g", "counter", {"to": 87, "unit": "%", "sub": "Share of DLF held by the Singh family after the IPO", "eyebrow": "June 2007", "src": "DLF IPO, June 2007", "count": 1.0})),
         ("Within weeks", ("f", "dlf-v-stocks", 1)),
         ("and K P Singh's", ("g", "counter", {"pre": "₹", "to": 1, "unit": "LAKH CRORE", "sub": "Value of KP Singh's stake, July 2007", "eyebrow": "One of India's richest", "src": "Business Standard, 23 Jul 2007", "count": .01})),
         ("One of the richest", ("s", "dlf-h-tradingscreens", IN, ILL)), ("Built on land", ("s", "dlf-h-fieldtowers", IN, ILL), {"kin": {"text": "BUILT ON LAND BOUGHT|ON *CREDIT*", "tag": ILL}})],
 "s13": [("But the jackpot", ("s", "dlf-h-crashscreen", IN, ILL), {"kin": {"text": "THE JACKPOT DID|*NOT* LAST", "tag": ILL}}),
         ("In January 2008", ("g", "counter", {"pre": "₹", "to": 1207, "unit": "/ SHARE", "sub": "DLF's peak share price, January 2008", "eyebrow": "The peak", "src": "Business Standard; Hindu BusinessLine via EPC World, 2016", "count": 1.2})),
         ("Then the global", ("s", "dlf-h-newspapers2008", IN, ILL), {"lower": ("SEPTEMBER 2008", "Global financial crisis")}),
         ("Lehman Brothers", ("g", "fact", {"year": "2008", "kicker": "Global financial crisis", "text": "Lehman Brothers collapses. Banks stop lending.", "src": "15 September 2008", "type": 1.0})),
         ("and home buyers", ("s", "dlf-h-emptysales", IN, ILL), {"kin": {"text": "BUYERS STOP *BUYING*", "tag": ILL}}),
         ("By February 2009", ("g", "counter", {"pre": "₹", "to": 153, "unit": "/ SHARE", "sub": "DLF's all-time low close, 2 February 2009", "eyebrow": "The crash", "src": "Business Standard, 3 Feb 2009", "count": 1.0})),
         ("Nearly nine", ("g", "chart", {"data": [["JAN 2008", 1207], ["FEB 2009", 153]], "mx": 1350, "hi": 1, "pre": "₹", "dec": 0, "eyebrow": "DLF share price", "unit": "rupees per share", "src": "BUSINESS STANDARD, 3 FEB 2009; HINDU BUSINESSLINE", "title": '<span style="color:var(--red)">87%</span> GONE IN A YEAR'})),
         ("And the debt", ("s", "dlf-h-debtledger", IN, ILL)),
         ("By the end of 2011", ("g", "counter", {"pre": "₹", "to": 22758, "unit": "CRORE", "sub": "DLF's debt, end of December 2011", "eyebrow": "The debt", "src": "Business Standard, 20 Mar 2012", "count": 1.4})),
         ("For years", ("s", "dlf-h-forsale", IN, ILL), {"kin": {"text": "SELLING LAND TO|*PAY THE BANKS*", "tag": ILL}}),
         ("The rescue came", ("w", "dlf-w-moi-in", IN), {"kin": {"text": "THE RESCUE CAME FROM|*THE FAMILY*"}}),
         ("In 2017", ("g", "fact", {"year": "2017", "kicker": "The rescue", "text": "KP Singh's family sells its entire 40% stake in DLF's rental arm for ₹11,900 crore.", "src": "Business Standard / PTI, 25 Aug and 27 Dec 2017", "type": 1.6})),
         ("the company that owns", ("w", "dlf-w-cyberhub2b", IN), {"lower": ("DLF CYBER CITY", "Gurugram")}),
         ("most of it to", ("f", "dlf-v6-singapore-1", 1), {"lower": ("GIC", "Singapore's sovereign wealth fund")}),
         ("That money went", ("s", "dlf-h-signing2017", IN, ILL), {"kin": {"text": "BACK INTO DLF.|TO *CUT THE DEBT*", "tag": ILL}}),
         ("The family gave", ("s", "dlf-h-officesaved", IN, ILL), {"kin": {"text": "GAVE UP THE OFFICES|TO *SAVE THE COMPANY*", "tag": ILL}})],
 "s10": [("Fast forward", ("w", "dlf-w-gskyline", IN), {"lower": ("TODAY", "Gurugram")}),
         ("In 2025", ("g", "counter", {"pre": "₹", "to": 2, "unit": "LAKH CRORE", "sub": "DLF's value, India's most valuable real estate company", "eyebrow": "Hurun India Real Estate 150, 2025", "src": "GROHE-Hurun India Real Estate 150, via Business Standard, 31 Jul 2025", "count": .01})),
         ("the most valuable", ("f", "dlf-v5-office-1", 1), {"kin": {"text": "INDIA'S MOST *VALUABLE*|REAL ESTATE COMPANY"}}),
         ("Remember the offices", ("w", "dlf-w-cybermetro", IN)), ("D L F kept them", ("w", "dlf-w-epitome", IN), {"kin": {"text": "DLF *KEPT* THEM"}}),
         ("Today its rental", ("g", "counter", {"to": 45, "unit": "MILLION SQ FT", "sub": "Offices and shopping malls DLF rents out, about", "eyebrow": "The rental empire", "src": "Business Standard, 25 May 2025 and 4 Aug 2025", "count": 1.2})),
         ("and earns more", ("w", "dlf-w-moi", IN), {"kin": {"text": "*₹6,000 CRORE+* IN RENT|EVERY YEAR"}}),
         ("And it is still", ("s", "dlf-h-downtown", IN, ILL), {"kin": {"text": "STILL *BUILDING*", "tag": ILL}}), ("A new business district", ("f", "dlf-v5-crane-3", 1), {"lower": ("UNDER CONSTRUCTION", "Downtown Gurugram")}),
         ("and more than seventeen", ("f", "dlf-v5-crane-1", 1), {"kin": {"text": "*17 MILLION SQ FT*|UNDER CONSTRUCTION"}})],
 "s11": [("But the real", ("f", "dlf-v5-penthouse-1", 1), {"kin": {"text": "THE SIGNATURE IS AT|THE VERY *TOP*"}}), ("On Golf Course Road", ("f", "dlf-v5-golf-2", 1), {"lower": ("GOLF COURSE ROAD", "Gurugram")}),
         ("D L F first sold", ("g", "counter", {"pre": "₹", "to": 22500, "unit": "/ SQ FT", "sub": "Launch price at The Camellias, 2014, about", "eyebrow": "The Camellias", "src": "Realty n More, 7 Dec 2024", "count": 1.4})),
         ("In December 2024", ("f", "dlf-v5-luxapt-1", 1)),
         ("one hundred and ninety", ("g", "counter", {"pre": "₹", "to": 190, "unit": "CRORE", "sub": "One penthouse at The Camellias, registered December 2024", "eyebrow": "The Camellias", "src": "Business Standard, 9 Dec 2024; The Tribune", "count": 1.2})),
         ("One of the biggest", ("f", "dlf-v5-skyline-3", 1), {"kin": {"text": "ONE OF INDIA'S *COSTLIEST*|APARTMENT DEALS"}}),
         ("Right across", ("s", "dlf-h-luxtowers", IN, ILL), {"lower": ("THE DAHLIAS", "Gurugram"), "tag": ILL}),
         ("By September 2025", ("g", "counter", {"pre": "₹", "to": 16000, "unit": "CRORE", "sub": "221 apartments sold at The Dahlias by September 2025, nearly", "eyebrow": "The Dahlias", "src": "Business Today, 2 Nov 2025; Outlook Business", "count": 1.4})),
         ("That is about", ("f", "dlf-v5-pool-1", 1), {"kin": {"text": "ABOUT *₹72 CRORE*|PER HOME"}}),
         ("And near the Dwarka", ("w", "dlf-w-dwarkaexp", IN), {"lower": ("DWARKA EXPRESSWAY", "Gurugram")}), ("its Privana North", ("s", "dlf-h-soldout", IN, ILL)),
         ("sold out in a single", ("f", "dlf-v5-mall-3", 1), {"kin": {"text": "*₹11,000 CRORE*.|SOLD OUT IN A WEEK"}}),
         ("Gurgaon's farmland", ("f", "dlf-v5-penthouse-3", 1)), ("is now home", ("s", "dlf-h-penthouse", IN, ILL), {"kin": {"text": "FROM FARMLAND|TO *₹190 CRORE* HOMES", "tag": ILL}})],
 "s08": [("But a city built", ("w", "dlf-w-belvedere", IN)), ("Gurugram still", ("s", "dlf-h-drain", IN, ILL), {"kin": {"text": "STILL *FLOODS*", "tag": ILL}}),
         ("because its drains", ("f", "dlf-v-flooded", 3)), ("Roads, water", ("f", "dlf-v-monsoon", 6)), ("arrived after", ("w", "dlf-w-sector47", IN), {"kin": {"text": "THE TOWERS CAME *FIRST*"}}),
         ("And success brought", ("s", "dlf-h-prospectus", IN, ILL)),
         ("In 2014", ("g", "fact", {"year": "2014", "kicker": "Market regulator", "text": "SEBI bars DLF and top officials from markets for 3 years, alleging it hid information in its IPO.", "src": "SEBI order, Oct 2014", "type": 1.6})), ("alleging it hid", ("s", "dlf-h-redacted", IN, ILL)),
         ("In 2015", ("g", "fact", {"year": "2015", "kicker": "Appeals tribunal", "text": "The tribunal sets the ban aside, 2 to 1. SEBI appeals to the Supreme Court.", "src": "Securities Appellate Tribunal, 13 Mar 2015", "type": 1.4})), ("SEBI appealed", ("w", "dlf-w-supremecourt", IN), {"lower": ("NEW DELHI", "Supreme Court of India")})],
 "s09": [("So what does", ("w", "dlf-w-gbanner", IN), {"kin": {"text": "SO WHAT DOES THIS|*TEACH* US?"}}), ("Land prices are", ("f", "dlf-v6-farmer-3", 1), {"kin": {"text": "LAND PRICES ARE|NOT MADE BY *LAND*"}}), ("They are made by", ("f", "dlf-px-glass-1", 1), {"kin": {"text": "LAWS AND *EMPLOYERS*|SET THE PRICE"}}),
         ("Delhi's 1957", ("g", "map", {"state": "ban", "title": "1957: DELHI SHUTS THE DOOR", "eyebrow": "Rules", "at": .3})),
         ("Haryana's 1975", ("g", "map", {"state": "haryana", "title": "1975: HARYANA LETS THEM IN", "eyebrow": "Rules"})),
         ("And one company", ("w", "dlf-w-cyberhub3", IN)), ("turned fields", ("w", "dlf-w-galleria", IN)),
         ("If you want", ("s", "dlf-h-nextcity", IN, ILL), {"kin": {"text": "WHERE IS THE|*NEXT* GURUGRAM?", "tag": ILL}}), ("do not look", ("s", "dlf-h-brochures", IN, ILL), {"kin": {"text": "IGNORE THE *BROCHURES*", "tag": ILL}}), ("Look at which state", ("s", "dlf-h-statemap", IN, ILL), {"kin": {"text": "WATCH WHICH STATE|CHANGES ITS *RULES*", "tag": ILL}}),
         ("and where the next", ("f", "dlf-px-constr-4", 1), {"kin": {"text": "AND WHERE THE *JOBS*|ARE GOING"}})],
 "s12": [("If this story", ("f", "dlf-v5-golf-3", 1)), ("hit like", ("g", "outro", {"like": .1, "sub": 1.0, "share": 4.5}))],
}
CHAP = {"s02": ("Chapter 1", "THE BAN", "dlf-h-lockedgate"), "s03": ("Chapter 2", "THE SOLDIER", "dlf-h-cavalry1950s"), "s04": ("Chapter 3", "THE BET", "dlf-h-soil"),
        "s05": ("Chapter 4", "THE JEEP", "dlf-h-jeepbonnet"), "s06": ("Chapter 5", "THE SPARK", "dlf-h-crt1997"), "s07": ("Chapter 6", "THE JACKPOT", "dlf-h-ipo2007"),
        "s13": ("Chapter 7", "THE CRASH", "dlf-h-stalledsite"), "s10": ("Chapter 8", "THE EMPIRE", "dlf-w-moi-out"), "s08": ("Chapter 9", "THE PRICE", "dlf-h-floodcrack")}
ORDER = ["s01", "TITLE", "s02", "s03", "s04", "s05", "s06", "s07", "s13", "s10", "s11", "s08", "s09", "s12"]
SEGLEN = {s: dur_of(f"{MEDIA}/dlf-{s}.mp3") for s in PLAN}
SEGLEN["s09"] = cue(words("s09"), "Send this") - 0.15  # spoken outro replaced by s12
CH_DUR, TITLE_DUR, END_TAIL = 2.6, 4.2, 5.0


def build_shots():
    shots, gjobs, ovjobs, tl, audio = [], [], [], 0.0, []
    def add(name, kind, dur, spec, extra=None):
        shots.append(dict(name=name, kind=kind, dur=dur, spec=spec, extra=extra or {}))
    for item in ORDER:
        if item == "TITLE":
            add("title", "g", TITLE_DUR, ("g", "chapter", {"img": M("dlf-h-title2"), "kicker": "TrueYards presents", "title": "HOW DLF TURNED FARMLAND", "title2": "INTO GURUGRAM", "size": 132, "tag": ILL}))
            tl += TITLE_DUR; continue
        if item in CHAP:
            k, t, img = CHAP[item]
            add(f"ch_{item}", "g", CH_DUR, ("g", "chapter", {"img": PH(img) if img.startswith("dlf-w") else M(img), "kicker": k, "title": t, "tag": None if img.startswith("dlf-w") else ILL}))
            tl += CH_DUR
        ws = words(item); L = SEGLEN[item]; plan = PLAN[item]
        starts, after = [], 0.0
        for row in plan:
            t0 = 0.0 if not starts else cue(ws, row[0], after); starts.append(t0); after = t0 + .01
        audio.append((item, tl))
        for i, row in enumerate(plan):
            t0 = starts[i]; t1 = starts[i + 1] if i + 1 < len(plan) else L + (END_TAIL if item == ORDER[-1] else 0.35)
            add(f"{item}_{i:02d}", row[1][0], round(t1 - t0, 3), row[1], row[2] if len(row) > 2 else None)
        tl += L + (END_TAIL if item == ORDER[-1] else 0.35)
    return shots, audio, tl


def render(shots):
    gj = []
    for s in shots:
        out = f"{SEG}/{s['name']}.mp4"
        if FORCE and os.path.exists(out): os.remove(out)
        k, sp, d = s["kind"], s["spec"], s["dur"]
        if k == "g":
            p = dict(sp[2]); p["dur"] = d
            gj.append({"name": s["name"], "out": out, "scene": sp[1], "dur": d, "p": p})
    if gj:
        json.dump(gj, open(f"{V}/gjobs.json", "w"))
        half = (len(gj) + 1) // 2
        json.dump(gj[:half], open(f"{V}/gj1.json", "w")); json.dump(gj[half:], open(f"{V}/gj2.json", "w"))
        p1 = subprocess.Popen(["node", f"{V}/gshot4k.cjs", f"{V}/gj1.json"]); p2 = subprocess.Popen(["node", f"{V}/gshot4k.cjs", f"{V}/gj2.json"])
    for s in shots:
        out = f"{SEG}/{s['name']}.mp4"; k, sp, d = s["kind"], s["spec"], s["dur"]
        if k in ("f", "c") and os.environ.get("SKIPF"): continue
        if k == "f":
            src = P(sp[1]); ln = dur_of(src); ss = min(sp[2], max(0, ln - d - .1))
            if ln < d + .05: ss = 0
            footage(out, src, ss, d, stab=sp[1] in STAB)
        elif k == "s":
            src = M(sp[1]) if sp[1].startswith(("dlf-i", "dlf-h", "dlf-th")) else (PH(sp[1]) if not sp[1].startswith("dlf-w") else PH(sp[1]))
            src = M(sp[1]) if sp[1].startswith(("dlf-i", "dlf-h", "dlf-th")) else PH(sp[1])
            mv = sp[2]
            still(out, src, d, *mv)
        elif k == "c":
            collage(out, [P(c) for c in sp[1]], d)
        elif k == "w":
            if not os.path.exists(PH(sp[1])): print("waiting for", sp[1]); continue
            z = sp[2]; still(out, PH(sp[1]), d, 1.0, 1.05, z[2], z[3], z[4], z[5], frame=True)
    if gj: p1.wait(); p2.wait()
    # overlays: Illustration tag and lower thirds
    ov = []
    for s in shots:
        tag = s["spec"][3] if s["kind"] == "s" and len(s["spec"]) > 3 else None
        low = s["extra"].get("lower"); kin = s["extra"].get("kin")
        if kin:
            p = dict(kin); p.setdefault("tag", tag)
            ov.append({"name": "ov_" + s["name"], "out": f"{SEG}/x_{s['name']}.mp4", "base": f"{SEG}/{s['name']}.mp4", "scene": "kinetic", "dur": s["dur"], "p": p, "alpha": True})
        elif tag or low:
            p = {"tag": tag} if not low else {"a": low[0], "b": low[1], "tag": tag}
            ov.append({"name": "ov_" + s["name"], "out": f"{SEG}/x_{s['name']}.mp4", "base": f"{SEG}/{s['name']}.mp4", "scene": "lower" if low else "tagonly", "dur": s["dur"], "p": p, "alpha": True})
    if any(not os.path.exists(f"{SEG}/{s['name']}.mp4") for s in shots if s["kind"] != "g"):
        if gj: p1.wait(); p2.wait()
        print("missing inputs; rerun later"); sys.exit(2)
    if ov:
        json.dump(ov, open(f"{V}/ovjobs.json", "w")); subprocess.run(["node", f"{V}/gshot4k.cjs", f"{V}/ovjobs.json"], check=True)
    final = []
    for s in shots:
        base = f"{SEG}/{s['name']}.mp4"; x = f"{SEG}/x_{s['name']}.mp4"
        final.append(x if os.path.exists(x) else base)
    return final


STAB = {"dlf-px-wheat-3", "dlf-px-village-2", "dlf-px-village-5", "dlf-px-farm-1", "dlf-px-crane-3", "dlf-v4-gurugram-4", "dlf-v4-gurugram-5"}


def collage(out, clips, d):
    if done(out): return
    import PIL.Image as I, PIL.ImageDraw as D
    for w, n in [(540, "mt"), (740, "mw")]:
        mp = f"{SEG}/{n}.png"
        if not os.path.exists(mp):
            m = I.new("L", (w, 780), 0); D.Draw(m).rounded_rectangle([0, 0, w - 1, 779], radius=26, fill=255); m.save(mp)
    tmp = out.replace(".mp4", ".tmp.mp4")
    fc = (f"color=c=0x1c1c1e:s=1920x1080:r=30:d={d}[bg];[0:v]scale=-2:780,crop=540:780,{GRADE}[a0];[a0][3:v]alphamerge[a];[1:v]scale=-2:780,crop=740:780,{GRADE}[b0];[b0][4:v]alphamerge[b];"
          f"[2:v]scale=-2:780,crop=540:780,{GRADE}[c0];[c0][3:v]alphamerge[c];[bg][a]overlay=x=-560+590*min(1\\,t/0.45)^0.4:y=150:shortest=1[o1];[o1][b]overlay=x=590:y=1080-930*min(1\\,t/0.4)^0.4:shortest=1[o2];"
          f"[o2][c]overlay=x=1960-610*min(1\\,max(0\\,t-0.15)/0.45)^0.4:y=150:shortest=1,scale=3840:2160:flags=lanczos,format=yuv420p[v]")
    run(["ffmpeg", "-v", "error", "-y", "-ss", "12", "-t", str(d), "-i", clips[0], "-ss", "3", "-t", str(d), "-i", clips[1], "-ss", "2", "-t", str(d), "-i", clips[2], "-i", f"{SEG}/mt.png", "-i", f"{SEG}/mw.png",
         "-filter_complex", fc, "-map", "[v]", "-frames:v", str(round(d * FPS)), "-an", *ENC, tmp])
    os.replace(tmp, out)


def assemble(final, audio, total):
    # frame-accurate: each file has round(d*30) frames; concat with copy
    open(f"{V}/list.txt", "w").write("".join(f"file '{f}'\n" for f in final))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{V}/list.txt", "-c", "copy", f"{V}/video.mp4"])
    vd = dur_of(f"{V}/video.mp4")
    ins, flt, labs = ["-i", f"{V}/video.mp4"], [], []
    for i, (s, t0) in enumerate(audio, 1):
        ins += ["-i", f"{MEDIA}/dlf-{s}.mp3"]; ms = int(t0 * 1000); flt.append(f"[{i}:a]atrim=0:{SEGLEN[s]:.3f},adelay={ms}|{ms}[v{i}]"); labs.append(f"[v{i}]")
    n = len(audio)
    flt.append(f"{''.join(labs)}amix=inputs={n}:normalize=0:duration=longest[vo]")
    # documentary score: one cue per chapter, crossfaded, a boom under each chapter card, ducked under the voice
    st, t = {}, 0.0
    for s in build_shots()[0]:
        st[s["name"]] = t; t += s["dur"]
    starts = [0.0] + [st[k] for k in ("ch_s02", "ch_s03", "ch_s04", "ch_s05", "ch_s06", "ch_s07", "ch_s13", "ch_s10", "ch_s08", "s09_00")]
    cues = ["m01-open", "m02-ban", "m03-soldier", "m04-bet", "m05-jeep", "m06-spark", "m07-jackpot", "m12-crash", "m08-empire", "m09-price", "m10-lesson"]
    mus = []
    for i, (c, t0) in enumerate(zip(cues, starts)):
        a = max(0, t0 - .6); e = (starts[i + 1] + 1.2) if i + 1 < len(starts) else vd
        L = e - a; f = f"{MEDIA}/dlf-{c}.mp3"; ln = dur_of(f)
        ins += ["-i", f]; k = len(ins) // 2 - 1
        loop = ",aloop=loop=-1:size=2e9" if ln < L else ""
        flt.append(f"[{k}:a]aresample=44100{loop},atrim=0:{L:.3f},afade=t=in:d=1.2,afade=t=out:st={max(0, L - 2.2):.3f}:d=2.2,adelay={int(a*1000)}|{int(a*1000)}[m{i}]")
        mus.append(f"[m{i}]")
    hits = []
    for j, kname in enumerate(["ch_s02", "ch_s03", "ch_s04", "ch_s05", "ch_s06", "ch_s07", "ch_s13", "ch_s10", "ch_s08"]):
        ins += ["-i", f"{MEDIA}/dlf-m11-hit.mp3"]; k = len(ins) // 2 - 1; ms = int(max(0, st[kname] - .25) * 1000)
        flt.append(f"[{k}:a]aresample=44100,atrim=0:3.2,afade=t=out:st=2.2:d=1,volume=0.55,adelay={ms}|{ms}[h{j}]"); hits.append(f"[h{j}]")
    flt.append(f"{''.join(mus)}amix=inputs={len(mus)}:normalize=0:duration=longest,atrim=duration={vd},volume=0.30,afade=t=out:st={vd-3}:d=3[mu]")
    flt.append(f"{''.join(hits)}amix=inputs={len(hits)}:normalize=0:duration=longest[hx]")
    flt.append(f"[vo]asplit[vo1][vo2];[mu][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=650[duck];[vo2][duck][hx]amix=inputs=3:normalize=0:duration=longest,atrim=duration={vd},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{V}/dlf_v6.tmp.mp4"])
    os.replace(f"{V}/dlf_v6.tmp.mp4", f"{V}/dlf_v6.mp4")
    # captions file for YouTube (not burned)
    srt, k = [], 1
    for s, t0 in audio:
        ws = words(s); line, ls = [], None
        for i, (t, w) in enumerate(ws):
            if ls is None: ls = t
            line.append(w)
            end = ws[i + 1][0] if i + 1 < len(ws) else SEGLEN[s]
            if len(" ".join(line)) > 38 or w.endswith((".", "?", "!")) or i + 1 == len(ws):
                f = lambda x: f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(x*1000%1000):03d}"
                srt.append(f"{k}\n{f(t0+ls)} --> {f(t0+min(end, t+1.2))}\n{' '.join(line)}\n"); k += 1; line, ls = [], None
    open(f"{V}/dlf_v6.srt", "w").write("\n".join(srt))
    print("video", vd, "s")


if __name__ == "__main__":
    shots, audio, total = build_shots()
    print(len(shots), "shots, timeline", round(total, 1), "s; longest", max(s["dur"] for s in shots), "; shortest", min(s["dur"] for s in shots))
    if "--plan" in sys.argv:
        for s in shots: print(f"{s['name']:10s} {s['dur']:6.2f} {s['kind']} {s['spec'][1] if s['kind']!='g' else s['spec'][1]}")
        sys.exit()
    final = render(shots)
    assemble(final, audio, total)
