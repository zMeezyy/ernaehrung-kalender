# 08.12.2026 (Di 19:45): Jakob hat heute nichts gegessen, nicht eingekauft. Di-Abend + Mi nur aus Vorrat, Do-Einkauf für Do bis Mo.
import json
src=open('mk_2026-12-08.py',encoding='utf-8').read()
exec(src[:src.index('P={')])
FK="Kräuterfrischkäse 0,2 %"
DIPF="Kräuter-Dip: {s} g Kräuterfrischkäse (Exquisa 0,2 %), 1 bis 2 EL Wasser, 1 Prise Knoblauch granuliert und Pfeffer in einer kleinen Schale glatt rühren."
r("Overnight Oats Honig-Zimt mit Skyr","fruehstueck",5,[["Haferflocken",80],["Milch 1,5 %",250],["Skyr",50],["Honig",15]],
  ["Am Vorabend 80 g Haferflocken, 250 ml Milch, 50 g Skyr (der Rest aus dem Becher), 1 EL Honig (15 g) und ½ TL Zimt in die Oats-Box.","Gut umrühren, Deckel drauf, über Nacht in den Kühlschrank.","Morgens umrühren und kalt essen. Kreatin und Omega-3 dazu."],
  hin=["Alles aus deinem Vorrat."])
r("Overnight Oats Honig-Zimt","fruehstueck",5,[["Haferflocken",80],["Milch 1,5 %",250],["Honig",20]],
  ["Am Vorabend 80 g Haferflocken, 250 ml Milch, 1 gehäuften EL Honig (20 g) und ½ TL Zimt in die Oats-Box.","Gut umrühren, Deckel drauf, über Nacht in den Kühlschrank.","Morgens umrühren und kalt essen. Kreatin und Omega-3 dazu."],
  hin=["Nur haltbare Zutaten."])
r("Toast mit körnigem Frischkäse und Leberwurst","snack",3,[["Vollkorntoast",56],["Körniger Frischkäse",65],["Leberwurst",40]],
  ["2 Scheiben Toast (gern getoastet), eine mit Leberwurst (40 g), eine mit körnigem Frischkäse (65 g, ein Drittel vom Becher) bestreichen. Pfeffern."])
r("Toast mit körnigem Frischkäse und Leberwurst, dazu 1 Apfel","snack",3,[["Vollkorntoast",56],["Körniger Frischkäse",65],["Leberwurst",40],["Apfel",150]],
  ["2 Scheiben Toast (gern getoastet), eine mit Leberwurst (40 g), eine mit körnigem Frischkäse (65 g, ein Drittel vom Becher) bestreichen. Pfeffern.","Dazu der große Apfel."])
r("Shake Hafer-Erdnussbutter","shake",5,[["Milch 1,5 %",300],["Haferflocken",50],["Erdnussbutter",25],["Honig",15]],
  ["300 ml Milch, 50 g Haferflocken, gut 1 EL Erdnussbutter (25 g), 1 EL Honig (15 g) und 1 Prise Zimt in den Mixer.","45 Sek. mixen, gleich trinken."],hin=["Ohne Obst, alles aus dem Vorrat."])
r("Bratkartoffeln mit 2 Spiegeleiern, dazu Gurke mit Skyr-Kräuter-Dip","haupt",35,
  [["Kartoffeln",400],["Ei",120],["Rapsöl",15],["Gurke",200],["Skyr",50],["Gewürze",3]],
  ["Kartoffeln waschen (Schale bleibt dran), in ca. 1,5 cm Würfel schneiden.",
   "28-cm-Pfanne mittlere bis hohe Stufe, 2 TL Öl. Kartoffeln hinein, salzen. Deckel drauf, mittlere Stufe 10 Min., einmal wenden.",
   "Deckel ab, noch 8 bis 10 Min. braten und alle 2 Min. wenden, bis sie goldbraun sind und eine Gabel leicht reingeht. Pfeffer und ½ TL Paprika edelsüß drüber. Auf den Teller.",
   "1 TL Öl in die gleiche Pfanne, mittlere Stufe. Die letzten 2 Eier hineinschlagen, 3 bis 4 Min. braten, bis das Eiweiß fest ist. Salzen, auf die Kartoffeln legen.",
   DIP.format(s=50)+" Das ist der letzte Skyr.","Halbe Gurke (200 g) waschen, in Sticks schneiden, daneben essen. Die andere Hälfte mit Folie an der Schnittfläche in den Kühlschrank (für heute Abend)."],
  hin=["Alles aus deinem Vorrat."])
r("Zwiebel-Soja-Reis, dazu Paprika- und Gurken-Sticks mit Kräuter-Dip und 1 Glas Milch","haupt",25,
  [["Reis",110],["Zwiebel",80],["Butter",10],["Sojasauce",15],["Paprika",150],["Gurke",200],[FK,100],["Milch 1,5 %",300],["Gewürze",2]],
  [REIS.format(r=110,w=165),"1 Zwiebel in feine Streifen schneiden.",
   "Pfanne mittlere Stufe, 10 g Butter. Zwiebel 5 bis 6 Min. braten, bis sie goldbraun ist.",
   "Reis dazu, 1 EL Sojasauce (15 g), umrühren, 2 Min. mitbraten. Pfeffern.",
   DIPF.format(s=100),"Paprika entkernen, in Streifen; die halbe Gurke in Sticks. Neben den Dip legen.",
   "Reis auf den Teller, Gemüse mit Dip daneben, dazu 1 Glas Milch (300 ml)."],
  hin=["Die Hälfte vom Kräuterfrischkäse. Die andere Hälfte ist der Dip für die Pute am Donnerstag."])
r("Kräuter-Pute aus der Pfanne mit Reis, dazu Gurke mit Kräuter-Dip","haupt",30,
  [["Putenbrust",400],["Reis",200],["Rapsöl",10],["Honig",10],["Gurke",400],[FK,100],["Gewürze",4]],
  [REIS.format(r=200,w=300),"Die ganze Pute (400-g-Packung, heute gekauft) trocken tupfen, in ca. 2 cm Würfel. Mit Salz, Pfeffer, 1 TL Paprika edelsüß und 1 TL getrockneten Kräutern mischen.",
   "28-cm-Pfanne hohe Stufe, 2 TL Öl heiß werden lassen. Pute in einer Lage hineinlegen und 2 bis 3 Min. nicht bewegen, bis sie unten goldbraun ist. Dann wenden und noch 4 bis 5 Min. rundum braten.",
   "Hitze auf mittel, 1 TL Honig (10 g) drüber, 1 Min. schwenken, bis die Würfel glänzen. So prüfst du, ob sie durch ist: größtes Stück aufschneiden, innen weiß und kein rosa Saft.",
   DIPF.format(s=100)+" Die Hälfte in eine kleine Dose mit Deckel (für die 2. Portion), Kühlschrank.",
   "Gurke waschen, halbieren. Eine Hälfte in Sticks schneiden, die andere mit Folie an der Schnittfläche in den Kühlschrank.",
   "Die Hälfte von Pute und Reis essen, Gurke mit Dip daneben. Den Rest in die Meal-Prep-Box, 20 Min. offen abkühlen, Deckel drauf, Kühlschrank. Das ist dein Zug-Essen am Freitag."],
  port=2,auf=["Für den Zug kalt essen: Box, Dip-Dose und die halbe Gurke (Fr früh in Sticks schneiden, in eine Dose) erst kurz vor dem Losgehen aus dem Kühlschrank nehmen und bis ca. 14:00 essen. Zuhause: Pute und Reis in die Pfanne, 1 EL Wasser, Deckel drauf, mittlere Stufe 4 bis 5 Min."],
  hin=["Die ganze Packung wird verbraucht, nichts wird eingefroren. Passt die Pute nicht in einer Lage in die Pfanne, in zwei Runden braten.","Gurke und Kräuterfrischkäse aus deinem Vorrat."])
r("Zwiebel-Reis mit Spiegeleiern, dazu Karotten-Sticks mit Skyr-Kräuter-Dip","haupt",25,
  [["Reis",100],["Ei",180],["Zwiebel",80],["Rapsöl",10],["Sojasauce",10],["Karotten",150],["Skyr",50],["Gewürze",2]],
  [REIS.format(r=100,w=150),DIP.format(s=50),"Karotten schälen, in Sticks schneiden.",
   "1 Zwiebel in Streifen. Pfanne mittlere Stufe, 1 TL Öl, Zwiebel 5 Min. goldbraun braten. Reis und 2 TL Sojasauce dazu, 2 Min. mitbraten, auf den Teller.",
   "1 TL Öl in die Pfanne, 3 Eier hineinschlagen, 3 bis 4 Min. braten, bis das Eiweiß fest ist. Salzen, auf den Reis legen.",
   "Karotten-Sticks mit Dip daneben essen."],hin=["Aus Haltbarem, weil frisches Fleisch vom Donnerstag nicht bis Montag hält."])
r("Bratkartoffeln mit Spiegeleiern, dazu Karotten-Sticks mit Skyr-Kräuter-Dip","haupt",35,
  [["Kartoffeln",400],["Ei",180],["Rapsöl",15],["Karotten",150],["Skyr",50],["Gewürze",3]],
  ["Kartoffeln waschen (Schale bleibt dran), in ca. 1,5 cm Würfel schneiden.",
   "28-cm-Pfanne mittlere bis hohe Stufe, 2 TL Öl. Kartoffeln hinein, salzen. Deckel drauf, mittlere Stufe 10 Min., einmal wenden.",
   "Deckel ab, noch 8 bis 10 Min. braten und alle 2 Min. wenden, bis sie goldbraun sind und eine Gabel leicht reingeht. Pfeffer und ½ TL Paprika edelsüß drüber. Auf den Teller.",
   "1 TL Öl in die gleiche Pfanne, mittlere Stufe. 3 Eier hineinschlagen, 3 bis 4 Min. braten, bis das Eiweiß fest ist. Salzen, auf die Kartoffeln legen.",
   DIP.format(s=50),"Karotten schälen, in Sticks schneiden, daneben essen."],
  hin=["Kartoffeln aus deinem Vorrat. Ohne Fleisch, weil frisches Fleisch vom Donnerstag nicht bis Montag hält."])
P={"dienstag":"2026-12-08","einkauf_do":"2026-12-10","budget":60,
 "ziel":"ca. 2.900 bis 3.100 kcal, 130 bis 150 g Protein.",
 "preis_quelle":"Schätzpreise für Rewe-Eigenmarken (ja!, Stand November). Rewe-Angebote nicht geprüft.",
 "neu":["Neu geplant am Di 08.12. um 19:45: Jakob hat heute noch nichts gegessen und war nicht einkaufen. Di-Abend und Mi nur aus dem Vorrat, kein Di-Einkauf. Do-Einkauf deckt Do bis Mo.",
        "Passierte Tomaten (vermutlich verdorben) nicht eingeplant. Nährwerte Exquisa 0,2 % geschätzt.",
        "Fleisch mit Reis, Gemüse roh daneben mit Dip. Alles in der Pfanne. Kein Fisch. Nichts wird eingefroren."],
 "rezepte":R,"vorrat_da":{"Skyr":150,"Milch 1,5 %":2200,"Butter":200,"Ei":240,"Gurke":800,"Paprika":150,"Karotten":950,
   "Apfel":300,"Haferflocken":600,"Vollkorntoast":500,"Erdnussbutter":200,"Kartoffeln":1000,"Zwiebel":400,
   "Körniger Frischkäse":200,FK:200,"Leberwurst":125,"TK-Beeren":150},"tage":[]}
D=P["tage"]
def T(iso,zus,mahl,vor=None,voll=True,wiegen=True):
    d={"iso":iso,"zusatz":zus,"voll":voll,"wiegen":wiegen,"mahl":[{"u":a,"l":b,"t":c,"kurz":k,**({"n":n} if n else {}),**({"rest":True} if rs else {})} for a,b,c,k,n,rs in mahl]}
    if vor: d["vor"]=vor
    D.append(d)
def ISO(u): return (u,"Isoclear","Isoclear-Shake","Isoclear",None,False)
KP="Kräuter-Pute aus der Pfanne mit Reis, dazu Gurke mit Kräuter-Dip"
TL="Toast mit körnigem Frischkäse und Leberwurst"
T("2026-12-08","nur Vorrat, ab 19:45",[
 ("20:00","Frühstück","Overnight Oats Beeren mit Honig","deine Oats von gestern","Mo angesetzt, steht im Kühlschrank",True),ISO("20:00"),
 ("21:00","Abendessen","Reis mit Rührei, dazu Karotten-Sticks mit Skyr-Kräuter-Dip","Rührei-Reis + Karotten-Dip",None,False),
 ("22:30","Shake","Shake Apfel-Zimt mit Erdnussbutter","Shake Apfel","kleiner Apfel",False),
 ("23:30","Snack",TL,"Toast Leberwurst + Frischkäse",None,False)],
 vor=["Oats Honig-Zimt mit Skyr für Mi ansetzen"],voll=False)
T("2026-12-09","nur Vorrat",[
 ("11:00","Frühstück","Overnight Oats Honig-Zimt mit Skyr","Oats Honig-Zimt",None,False),
 ("13:30","Snack",TL+", dazu 1 Apfel","Toast Leberwurst + Apfel",None,False),
 ("16:00","Mittag","Bratkartoffeln mit 2 Spiegeleiern, dazu Gurke mit Skyr-Kräuter-Dip","Bratkartoffeln + Spiegeleier",None,False),
 ISO("18:00"),
 ("19:30","Shake","Shake Hafer-Erdnussbutter","Shake Hafer-Erdnuss",None,False),
 ("21:30","Abendessen","Zwiebel-Soja-Reis, dazu Paprika- und Gurken-Sticks mit Kräuter-Dip und 1 Glas Milch","Zwiebel-Reis + Gemüse-Dip + Milch",None,False)],
 vor=["Oats Honig-Zimt für Do ansetzen"])
T("2026-12-10","Einkauf Do (vor dem Mittag)",[
 ("11:00","Frühstück","Overnight Oats Honig-Zimt","Oats Honig-Zimt",None,False),
 ("13:00","Snack","Toast mit Honig und Banane","Honigtoast + Banane",None,False),
 ("14:30","Mittag",KP,"Kräuter-Pute ×2","doppelt, 2. Portion = Zug Fr",False),
 ("17:00","Snack",TL,"Toast Leberwurst + Frischkäse",None,False),
 ("18:30","Shake","Masse-Shake Banane-Hafer","Shake Banane",None,False),
 ("21:30","Abendessen","Reis mit Rührei, dazu Karotten-Sticks mit Skyr-Kräuter-Dip","Rührei-Reis + Karotten-Dip",None,False)],
 vor=["Oats Banane mit Skyr für Fr ansetzen","2 Eier im Eierkocher für Fr"])
T("2026-12-11","spätestens 12:15 los",[
 ("07:30","Frühstück","Overnight Oats Banane mit Skyr","Oats Banane",None,False),
 ("10:00","Snack","2 Eier aus dem Eierkocher und 1 Apfel","2 Eier + Apfel",None,False),
 ("11:50","Shake","Mini-Shake vor der Abfahrt","Mini-Shake",None,False),
 ("13:30","Zug",KP,"Kräuter-Pute kalt","Rest vom Do, kalt im Zug; Gurke und Dip in Dosen",True),
 ("16:00","Zug","Mandarinen","Mandarinen","einpacken",False)],voll=False)
T("2026-12-13","Rückkehr",[("21:00","Snack","Skyr mit Honig und Haferflocken","Skyr Hafer",None,False)],
 vor=["Oats Honig-Zimt für Mo ansetzen"],voll=False,wiegen=False)
T("2026-12-14","aus Haltbarem",[
 ("11:00","Frühstück","Overnight Oats Honig-Zimt","Oats Honig-Zimt","So-Abend angesetzt",False),
 ("13:00","Snack","Toast mit Honig und Banane","Honigtoast + Banane",None,False),
 ("14:30","Mittag","Reis mit Rührei, dazu Karotten-Sticks mit Skyr-Kräuter-Dip","Rührei-Reis + Karotten-Dip",None,False),
 ("17:00","Snack","Mandarinen","Mandarinen",None,False),
 ("18:30","Shake","Masse-Shake Banane-Hafer","Shake Banane",None,False),ISO("19:30"),
 ("21:30","Abendessen","Bratkartoffeln mit Spiegeleiern, dazu Karotten-Sticks mit Skyr-Kräuter-Dip","Bratkartoffeln + Spiegeleier",None,False)],
 vor=["Oats für Di ansetzen (steht im nächsten Plan)"])
used={m["t"] for t in D for m in t["mahl"]}
P["rezepte"]={k:v for k,v in R.items() if k in used}
json.dump(P,open('plan 2026-12-08.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
