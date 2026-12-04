# All facts sourced in notes.md
NAME="Greenville Air & Heat"; LEGAL="Greenville Air & Heat Inc."
BASE="https://rgwebd.github.io/greenvilleairheat/"; REPO="greenvilleairheat"
PHONE="(903) 455-8416"; TEL="+19034558416"; EMAIL="greenvilleair@att.net"
STREET="2905 TX-34"; CITY="Greenville"; REGION="TX"; ZIP="75402"; LAT=33.0646837; LNG=-96.1096277
GMAPS="https://maps.app.goo.gl/uQCH93cKrNyPunXL6"
DIRS="https://www.google.com/maps/dir/?api=1&destination=Greenville+Air+%26+Heat,+2905+TX-34,+Greenville,+TX+75402"
FB="https://www.facebook.com/pages/Greenville-Air-Heat/116786431679724"
TACL="TACL B022990E"; TECL="TECL 23975"
TAG="Serving North Texas for over 50 Years!"
# day index 0=Mon
HOURS=[("Monday","7 AM","7 PM",7,19),("Tuesday","7 AM","7 PM",7,19),("Wednesday","7 AM","7 PM",7,19),("Thursday","7 AM","7 PM",7,19),("Friday","7 AM","7 PM",7,19),("Saturday","9 AM","3 PM",9,15),("Sunday","9 AM","3 PM",9,15)]
REVIEWS=[("Don Crump",5,"a year ago","My old system went out, so I had to get a whole new system. The did a great job and respected my property inside and out. Definitely will be recommending them. Thanks.")]
STARS_ONLY=[("DEBORAH SCOTT",5,"a year ago"),("Tony G",5,"3 years ago")]
RATING=4.0; RCOUNT=4
FINANCE=["GreenSky","Wells Fargo","OneMain Financial"]
PAY=["Cash","Check","Visa","MasterCard","Discover","American Express"]
BRANDS=[("Goodman","u-goodman"),("Trane","u-trane"),("Rheem","u-rheem")]
EDDIE="Eddie Sanders"
# areas: name, lat, lng, county group
AREAS=[("Greenville",33.138,-96.111,"hunt"),("Caddo Mills",33.067,-96.227,"hunt"),("Campbell",33.149,-95.953,"hunt"),("Celeste",33.294,-96.194,"hunt"),
("Commerce",33.247,-95.900,"hunt"),("Lone Oak",32.996,-95.945,"hunt"),("Merit",33.214,-96.281,"hunt"),("Quinlan",32.910,-96.135,"hunt"),("Wolfe City",33.371,-96.069,"hunt"),
("Union Valley",32.928,-96.252,"hunt"),("Poetry",32.866,-96.272,"hunt"),
("Rockwall",32.931,-96.460,"rockwall"),("Fate",32.941,-96.381,"rockwall"),("Heath",32.837,-96.475,"rockwall"),("Royse City",32.975,-96.333,"rockwall"),("Rowlett",32.903,-96.564,"rockwall"),
("McKinney",33.198,-96.615,"collin"),("Melissa",33.286,-96.573,"collin"),("Princeton",33.180,-96.498,"collin"),("Farmersville",33.163,-96.360,"collin"),("Josephine",33.061,-96.307,"collin"),
("Nevada",33.042,-96.373,"collin"),("Wylie",33.015,-96.539,"collin"),("Sachse",32.976,-96.595,"collin"),
("Leonard",33.379,-96.247,"beyond"),("Trenton",33.431,-96.339,"beyond"),("Sulphur Springs",33.139,-95.601,"beyond")]
AREA_LIST_25=["Caddo Mills","Campbell","Celeste","Commerce","Farmersville","Fate","Greenville","Heath","Josephine","Leonard","Lone Oak","McKinney","Melissa","Merit","Nevada","Princeton","Quinlan","Rockwall","Rowlett","Royse City","Sachse","Sulphur Springs","Trenton","Wolfe City","Wylie"]

# Services: slug, name, short, mode, icon, tag(prop), photo, lead, body paragraphs, list title, list, process?, faqs, cta (title,sub)
SERVICES=[
 dict(slug="air-conditioning",name="Air Conditioning",short="Repairs on all major brands, replacements, new installations and heat pumps.",mode="cool",icon="snow",photo="truck",tag="COOL · A/C",
  lead="When North Texas heats up, we keep you cool. Repairs on all major brands, plus replacements, installations and heat pumps.",
  body=["Here at Greenville Air & Heat we perform repairs on all major brands of air conditioners. We also do replacements, installations, new installations and heat pumps.",
        "If you need a quote for replacement equipment or a new installation, give us a call. We do residential and commercial work, and we're a licensed air conditioning contractor in the State of Texas.",
        "Our technicians are fully trained and experienced in installing new equipment upgrades or replacements, air conditioning repairs and tune-ups to help prevent costly breakdowns."],
  lt="What we do on the cooling side",lst=["Air conditioner repairs, all major brands","Replacement systems","Installations and new installations","Heat pumps","Residential and commercial work","Tune-ups that help prevent costly breakdowns"],
  faqs=[("Do you work on my brand of air conditioner?","Yes. We perform repairs on all major brands of air conditioners, and we service all equipment makes and models."),
        ("Can you quote a replacement or a new install?","Yes. Give us a call at (903) 455-8416 for a quote on replacement equipment or a new installation."),
        ("Do you do commercial air conditioning?","Yes. We do residential and commercial work.")],
  cta=("A/C quit on you?","Call and we'll get your comfort level back on track.")),
 dict(slug="heating",name="Heating",short="Gas, electric, 2-stage and 90 percent furnaces, heat pumps and propane.",mode="heat",icon="flame",photo="fleet2",tag="HEAT · FURNACE",
  lead="Warm all winter. We repair, replace and install furnaces and heat pumps of every kind, including propane.",
  body=["Here at Greenville Air & Heat we perform repairs on all major brands. We also do replacements, installations and new installations: heat pumps, gas furnaces, electrical furnaces, 2-stage furnaces, 90 percent furnaces and propane.",
        "We do residential and commercial work. Give us a call today for all your heating needs, or for a quote on replacement equipment or a new installation."],
  lt="Heating systems we work on",lst=["Gas furnaces","Electrical furnaces","2-stage furnaces","90 percent furnaces","Heat pumps","Propane"],
  faqs=[("What kinds of heating systems do you service?","Heat pumps, gas furnaces, electrical furnaces, 2-stage furnaces, 90 percent furnaces and propane, on all major brands."),
        ("Can I get a quote on a new furnace?","Yes. Call (903) 455-8416 for a quote on replacement equipment or a new installation.")],
  cta=("Cold house?","Call us and we'll get the heat back on.")),
 dict(slug="repairs-replacements",name="Repairs & Replacements",short="Rapid emergency service 7 days a week for repairs that can't wait.",mode="cool",icon="wrench",photo="van",tag="REPAIR · 7 DAYS",
  lead="When your heating or cooling system needs first aid, Greenville Air & Heat is only a phone call away.",
  body=["Rapid emergency services are available 7 days a week for HVAC repairs that can't wait, or we can be there at a time that's convenient for you.",
        "Whether it's a heat pump, air conditioner, thermostat or furnace, our highly trained technicians can quickly diagnose the problem and make the necessary repairs. We service all equipment makes and models, and no job is too large or too small.",
        "There are bound to be emergencies that come up every now and then. When this happens, give us a call and we will be there promptly to get your comfort level back on track."],
  lt="If your system can be fixed, we'll get the job done",lst=["Heat pumps","Air conditioners","Furnaces","Thermostats","Air cleaners"],
  faqs=[("Do you offer emergency service?","Yes. Rapid emergency services are available 7 days a week for HVAC repairs that can't wait."),
        ("Is any job too small?","No job is too large or too small. We service all equipment makes and models.")],
  cta=("Something quit?","Call now. Emergency service runs 7 days a week.")),
 dict(slug="maintenance-program",name="Maintenance Program",short="The Greenville Air Advantage Program: spring and fall precision tune-ups and member credits.",mode="care",icon="shield",photo="fleet",tag="CARE · GAP",
  lead="The Greenville Air Advantage Program. We've got you covered for all of your preventative maintenance needs.",
  body=["The preventative maintenance program makes sure your heating and air conditioning system is running at its most effective and energy-efficient level. The more you maintain your HVAC system, the more you can ensure the maximum life of your system, save money on your utility bills and improve your comfort level.",
        "Preventative maintenance finds minor issues early, while they're still minor, and avoids costly breakdowns and repairs. It helps you avoid system failures in severe hot or cold weather, when you rely on your heating and air conditioning the most.",
        "Did you know that 94% of all emergency breakdowns occur on non-maintained systems?"],
  lt="Benefits of being a GAP member",lst=["A spring and fall precision tune-up at an affordable rate","Priority scheduling","Advantage Program reduced pricing on any parts, labor or Freon","A $250.00 credit towards an indoor or outdoor unit","A $500.00 credit towards an entire replacement system","Lower utilities, fewer repairs, extended equipment life and improved comfort"],
  faqs=[("My equipment is new. Why would I need maintenance?","All equipment manufacturers now require routine maintenance inspections by a certified technician to honor their warranties. Unfortunately, most people don't know this until they have an issue, because most people don't read the fine print on warranty information."),
        ("What does the program include?","A spring and fall precision tune-up at an affordable rate, priority scheduling, reduced pricing on parts, labor and Freon, a $250.00 credit towards an indoor or outdoor unit and a $500.00 credit towards an entire replacement system."),
        ("How do I join?","Give us a call at (903) 455-8416 to find out more about the Greenville Air Advantage Program.")],
  cta=("Join the Advantage Program","Call to find out more and get your spring and fall tune-ups on the books.")),
 dict(slug="ac-upgrades",name="A/C Upgrades",short="Still running on R-22? Upgrade to newer, higher-efficiency equipment.",mode="cool",icon="arrowup",photo="fleet2",tag="UPGRADE · R-22",
  lead="Still running an older system on R-22? When you're ready for a service update, we're ready to help.",
  body=["As of January 2010, the refrigerant R-22 (what consumers call Freon®) is no longer allowed to be used in the manufacturing of new equipment. R-22 was the standard refrigerant for many years, but it was found to be harmful to our planet.",
        "Under the Montreal Protocol, caps were set to eliminate the production of R-22: a 35% reduction in 2004, a 65% reduction in 2010, a 90% reduction in 2015 and finally a 99.5% reduction in 2020. With high demand and shrinking supply, the price of each pound of R-22 refrigerant climbs.",
        "If you're considering replacing your existing air conditioning equipment, higher-efficiency products have already made the switch away from R-22. Give Greenville Air & Heat a call when you're ready for a service update."],
  lt="Signs it's time to talk upgrades",lst=["Your system was installed before 2010 and runs on R-22","R-22 refills are getting expensive","You're replacing an indoor or outdoor unit","You want higher-efficiency equipment"],
  faqs=[("Why does R-22 cost so much now?","Production of R-22 was capped and cut: 35% in 2004, 65% in 2010, 90% in 2015 and 99.5% in 2020. With high demand and little production, the price of each pound climbs."),
        ("Can new equipment use R-22?","No. As of January 2010, R-22 is no longer allowed to be used in the manufacturing of new equipment.")],
  cta=("Ready for a service update?","Call for a quote on new, higher-efficiency equipment.")),
 dict(slug="hvac",name="Residential & Commercial HVAC",short="A complete line of high-quality HVAC products and services for homes and businesses.",mode="care",icon="building",photo="truck",tag="HVAC · HOME + BIZ",
  lead="A complete line of high-quality products and services for residential and commercial customers in Hunt and Rockwall Counties.",
  body=["As a licensed HVAC company, Greenville Air & Heat offers a complete line of high-quality products and services to residential and commercial customers in Hunt and Rockwall Counties.",
        "We understand how important it is to feel comfortable indoors, and we know you value honesty, integrity and affordability in an HVAC service provider. We go the extra mile, not to meet your expectations but to exceed them.",
        "Whether you need HVAC repair in a hurry or a new installation that's done professionally, on time and within budget, the HVAC contractors at Greenville Air & Heat are only satisfied when you are."],
  lt="Who we work for",lst=["Homeowners","Commercial buildings and businesses","Industrial customers (electrical)","New installations and replacements","Repairs in a hurry"],
  faqs=[("Do you work on businesses as well as homes?","Yes. We perform residential, commercial and industrial services in Hunt and Rockwall Counties, and our service area reaches into Collin County too.")],
  cta=("Home or business, we're on it","Call for HVAC repair in a hurry or a quote on a new installation.")),
 dict(slug="electrical",name="Electrical",short="Industrial, commercial and residential electrical work led by a Master Electrician.",mode="power",icon="bolt",photo="fleet",tag="POWER · ELECTRICAL",
  lead="We're not only experts in air conditioning and heating. We do electrical work as well.",
  body=["Here at Greenville Air & Heat we handle all your electrical needs. Eddie Sanders is a Master Electrician with over 32 years of experience.",
        "If you need a panel upgrade or service upgrade, give us a call. We do industrial, commercial and residential work. Licensed electrical contractor, TECL 23975.",
        "Our company has over 30 years of experience in the electrical industry. We can even fix this! Give us a call today."],
  lt="Electrical work we take on",lst=["Panel upgrades","Service upgrades","Industrial electrical","Commercial electrical","Residential electrical"],
  faqs=[("Who does your electrical work?","Eddie Sanders, a Master Electrician with over 32 years of experience. Greenville Air & Heat is a licensed electrical contractor, TECL 23975."),
        ("Do you do commercial and industrial electrical?","Yes. We do industrial, commercial and residential work.")],
  cta=("Need an electrician?","Call and talk to the team behind TECL 23975.")),
 dict(slug="panel-upgrades",name="Panel & Service Upgrades",short="Give your home the power it needs: more circuits, fewer tripped breakers.",mode="power",icon="panel",photo="truck",tag="POWER · PANEL",
  lead="Many homes aren't built to handle the power we need today. Solve that by letting Greenville Air & Heat upgrade your main electrical panel.",
  body=["We're surrounded by electrical appliances and devices everywhere we look: the living room, the kitchen, the bedroom, the office. Even homes built 10 years ago weren't designed for the number of devices most people rely on every day.",
        "The solution is to upgrade your main electrical panel to one that can deliver the power you need. If you're renovating or planning an addition, a panel upgrade is usually required to power the additional circuits.",
        "Eddie Sanders is a Master Electrician with the experience to upgrade your panel, making sure the work is done to code and done safely."],
  lt="Upgrading your panel lets you",lst=["Add more outlets and circuits","Reduce overloaded breakers that constantly trip","Reduce over-crowded outlets","Power larger appliances such as dryers","Power remodeling or addition needs"],
  faqs=[("Do I need a panel upgrade for an addition?","If you're renovating or planning an addition, a panel upgrade is usually required to provide enough power to the additional circuits."),
        ("My breakers keep tripping. Can a new panel help?","Upgrading your electrical panel can reduce overloaded breakers that constantly trip and give your home the power it requires.")],
  cta=("Breakers tripping?","Call about a panel or service upgrade, done to code and done safely.")),
]
MODES={"cool":("COOL","#3ec5ff","68"),"heat":("HEAT","#ff6a2b","74"),"care":("AUTO","#3ddc84","72"),"power":("POWER","#ffd23f","72")}
JOBS=[("Journeyman Electrician","ONLY THE BEST Journeyman Electricians need apply!"),("Apprentice Electrician","ONLY THE BEST Apprentice Electricians need apply!"),
("HVAC Service Technician","ONLY THE BEST HVAC Service Technicians & Installers need apply!"),("HVAC Installer","ONLY THE BEST HVAC Installers need apply!"),("HVAC Installer Assistant","ONLY THE BEST HVAC Installer Assistants need apply!")]
COUNTIES={
 "hunt":dict(slug="hunt-county",name="Hunt County",lake="Lake Tawakoni",lead="Home base. Our shop sits on TX-34 in Greenville, and we have been serving the Hunt County area for many years, keeping homes cool in the summer and heating them in the winter.",
   p=["We take pride in the reputation we have worked so hard to earn in this area. From Commerce and Celeste in the north to Quinlan and Lone Oak near Lake Tawakoni in the south, our Hunt County list covers eleven towns around our Greenville shop.",
      "Air conditioning, heating, the Greenville Air Advantage maintenance program and full electrical work are all available across the county, for homes, businesses and industrial sites."]),
 "rockwall":dict(slug="rockwall-county",name="Rockwall County",lake="Lake Ray Hubbard",lead="We are now serving the Rockwall County area as well: Rockwall, Fate, Heath, Royse City and Rowlett.",
   p=["Rockwall County is a short run west of our Greenville shop along I-30. Out here, by Lake Ray Hubbard, we bring the same repairs, replacements, installations and maintenance we've built our name on in Hunt County.",
      "We perform residential, commercial and industrial services in Hunt and Rockwall Counties, and the same licensed A/C and electrical contractor that serves Greenville serves Rockwall County."]),
 "collin":dict(slug="collin-county",name="Collin County",lake="Lavon Lake",lead="We do commercial and residential services all around Hunt, Collin and Rockwall Counties, including McKinney, Princeton, Farmersville and Wylie.",
   p=["Collin County towns on our list stretch from Farmersville and Josephine on the Hunt County line across to Princeton, Melissa, McKinney, Wylie and Sachse, around Lavon Lake.",
      "Whether it's a new installation, an A/C repair that can't wait or a panel upgrade, our technicians bring the same service to Collin County that we bring to Greenville."]),
}
