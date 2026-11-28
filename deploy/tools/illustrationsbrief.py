import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVM", F + "DejaVuSansMono.ttf"))

PURPLE = colors.HexColor("#8a3ffc")
DARK = colors.HexColor("#1e172d")
MUTED = colors.HexColor("#5a4f6b")

h1 = ParagraphStyle("h1", fontName="DVB", fontSize=20, leading=25, textColor=DARK, spaceAfter=4)
h2 = ParagraphStyle("h2", fontName="DVB", fontSize=13, leading=17, textColor=PURPLE, spaceBefore=6, spaceAfter=4)
body = ParagraphStyle("b", fontName="DV", fontSize=9.5, leading=13.5, spaceAfter=4)
small = ParagraphStyle("s", fontName="DV", fontSize=8.5, leading=11.5, textColor=MUTED)
lab = ParagraphStyle("l", fontName="DVB", fontSize=8.5, leading=11.5, textColor=DARK)
cell = ParagraphStyle("c", fontName="DV", fontSize=8.5, leading=11.5)
mono = ParagraphStyle("m", fontName="DVM", fontSize=8.3, leading=11.6,
                      backColor=colors.HexColor("#f3effa"), borderPadding=6,
                      borderColor=colors.HexColor("#d9cdf0"), borderWidth=0.5, spaceBefore=4, spaceAfter=6)

STYLE_PHOTO = ("Photorealistic macro hobby photography, shot on a full-frame camera with a 100mm macro lens, "
               "shallow depth of field. Dark, moody workshop lighting: deep purple ambient light (#8a3ffc) with a "
               "turquoise accent light (#00f0ff) and a warm copper rim light (#c46d3e). Near-black background (#0b0710). "
               "Clean, sharp focus on the subject.")
STYLE_ART = ("Cinematic dark sci-fi concept art, painterly digital illustration, high detail, epic scale. "
             "Palette: near-black space (#0b0710), deep violet (#8a3ffc, #b14aee) and electric turquoise (#00f0ff), "
             "small accents of rusted copper (#c46d3e). Grimdark, industrial, mysterious atmosphere.")
NEG = ("No text, no letters, no numbers, no logos, no watermarks, no signatures, no frames or borders. "
       "No Warhammer or Games Workshop designs: no Space Marine-style power armour, no double-headed eagles, "
       "no aquila, no skull-and-wings emblems, no skeletal metal robots. Everything must be an original design.")

items = [
 # (nr, gruppe, titel, id, url, fil, alt, motiv_dk, prompt_en, stil)
 (1, "Workbench", "How to Paint Glowing Plasma Effects on Miniatures", 48, "/glowing-plasma-effects/",
  "WS-01-glowing-plasma-effects.jpg",
  "Painted miniature with a glowing turquoise plasma coil and reflected light on nearby armour",
  "Nærbillede af en malet miniature (originalt, kantet industrielt krigsmaskine-design) med en turkis plasmaspole, der lyser. Lyset kastes som et blødt skær på de nærmeste metalplader. En fin pensel er på vej ind mod glødet.",
  "Close-up of a hand-painted 32mm tabletop miniature of an original, bulky industrial sci-fi war machine with rivets and exposed pipes. A plasma coil in its chest glows bright turquoise, with a smooth gradient from white-hot centre to deep teal, and a soft halo of reflected light on the surrounding metal panels. The tip of a fine paintbrush enters the frame from the right, almost touching the glow. Paint pots blurred in the background.",
  "photo"),
 (2, "Workbench", "Easy Weathering Techniques for Miniatures", 43, "/easy-weathering-techniques/",
  "WS-02-easy-weathering-techniques.jpg",
  "Sponge chipping and grime streaks being applied to a small sci-fi tank miniature",
  "En lille sci-fi-kampvogn (miniature) under forvitring: en revet skumsvamp dupper mørkebrune slidmærker på kanterne, lodrette snavsstriber på siderne og en lille skål pigmentpulver ved siden af.",
  "A small sci-fi tank miniature in an original angular design, painted dark olive-grey, being weathered on a hobby desk. A hand holds a torn piece of foam sponge dabbing dark brown chips along the hull edges. Vertical grime streaks run down the side armour, and dusty earth-coloured pigment powder clings to the tracks. Small open jars of pigment powder and a used flat brush sit beside it.",
  "photo"),
 (3, "Workbench", "How to Paint Rust, Chipping and Battle Damage", 52, "/rust-and-battle-damage/",
  "WS-03-rust-and-battle-damage.jpg",
  "Close-up of miniature armour with layered rust, metallic chips and scratches",
  "Ekstremt nærbillede af en miniatures pansrede overflade med rust i lag: mørkebrunt i fordybninger, orange-brun tekstur og skarpe sølvfarvede afskalninger på kanterne. Ridser og en hobbykniv ligger i forgrunden.",
  "Extreme macro close-up of the armour plates of an original sci-fi miniature showing realistic layered rust: dark brown in the recesses, orange-brown rough rust texture in the middle, and bright silver metallic chips on the sharpest edges. Deep knife-scored scratches and dents tell a story of battle damage. A hobby knife lies blurred in the foreground.",
  "photo"),
 (4, "Workbench", "Object Source Lighting for Miniatures: Simple OSL Guide", 51, "/object-source-lighting/",
  "WS-04-object-source-lighting.jpg",
  "Hooded miniature holding a glowing lantern that lights its robes and base",
  "En miniature af en hætteklædt skikkelse holder en lanterne eller relikvie, der lyser turkis. Lyset falder på ansigt, kåbe og fodstykke og bliver svagere med afstanden. Resten af figuren er mørk. Dette er hovedeksemplet på OSL.",
  "A painted 32mm miniature of a hooded wanderer in a heavy robe, holding up an ornate lantern relic that glows turquoise. The painted light falls convincingly on the face, the folds of the robe and the textured base, strongest closest to the lantern and fading with distance; the back of the figure stays in deep shadow. Dark background, the miniature is the only light source in the scene.",
  "photo"),
 (5, "Workbench", "Kitbashing Guide: Build Unique Sci-Fi Miniatures", 49, "/kitbashing-guide/",
  "WS-05-kitbashing-guide.jpg",
  "Workbench with sprues, cut parts, putty and a half-built converted sci-fi miniature",
  "Overblik over et arbejdsbord: plastikrammer (sprues), afskårne dele, sidecutter, hobbykniv, en klat grøn modellerpasta og i midten en halvbygget, ombygget miniature, hvor dele fra flere sæt er sat sammen. Grå plast, umalet.",
  "A cluttered modeller's workbench seen at a 45-degree angle. Grey plastic sprues, loose cut-off parts, side cutters, a hobby knife, a pin vise and a blob of green modelling putty surround a half-built, unpainted grey plastic sci-fi figure in the centre that clearly combines parts from different kits: mismatched mechanical arm, scavenged backpack, improvised armour plates. A small parts box full of bits is open in the corner.",
  "photo"),
 (6, "Workbench", "3D Printed Terrain for Tabletop Games: Beginner Guide", 44, "/3d-printed-terrain/",
  "WS-06-3d-printed-terrain.jpg",
  "3D printer printing an industrial ruin wall next to painted tabletop terrain",
  "En 3D-printer (åben FDM-model) printer en ruinmur i industriel gotisk stil. Ved siden af står et færdigmalet stykke terræn med rust og drybrush. Printerens byggeplade lyser svagt.",
  "An open-frame desktop 3D printer in the middle of printing a grey, industrial-gothic ruined wall section for tabletop games, the nozzle mid-layer. Next to the printer stands a finished, painted piece of the same terrain set: weathered concrete, rusted girders and pipes, a light drybrush. Filament spool in the background, warm copper light on the painted piece, purple and teal light on the printer.",
  "photo"),
 (7, "Workbench", "Best Hobby Tools for Miniature Painting (2026)", 46, "/best-hobby-tools/",
  "WS-07-best-hobby-tools.jpg",
  "Flat lay of miniature painting tools: brushes, wet palette, cutters, knife and files",
  "Flat lay set ovenfra med de vigtigste værktøjer, pænt arrangeret på en mørk skæremåtte: tre fine pensler, en våd palet med farveklatter, sidecutter, hobbykniv, nålefile, pincet og en lille dagslyslampe i hjørnet. Ingen mærkenavne.",
  "Top-down flat lay of essential miniature painting tools neatly arranged on a dark cutting mat: three fine round brushes, a wet palette with a few blobs of paint, side cutters, a hobby knife, a set of needle files, tweezers and a small daylight lamp in the corner casting soft light. Unbranded tools, tidy grid composition with even spacing.",
  "photo"),
 (8, "Workbench", "Airbrush for Miniatures: Beginner Setup and First Paints", 45, "/airbrush-for-beginners/",
  "WS-08-airbrush-for-beginners.jpg",
  "Gravity-feed airbrush spraying primer onto miniatures on a turntable",
  "En gravity-feed airbrush med dobbelt funktion sprøjter en fin tåge af lys primer oppefra på en gruppe grå miniaturer på en drejeskive. Man kan se zenithal-effekten: lyst ovenfra, mørkt nedenunder.",
  "A dual-action gravity-feed airbrush held in a hand, spraying a fine visible mist of light grey paint from above onto a small group of black-primed original sci-fi miniatures standing on a rotating painting turntable. The zenithal highlight effect is clearly visible: the tops of the models are bright, the undersides stay dark. A small compressor hose curves out of frame; a spray booth glows softly behind.",
  "photo"),
 (9, "Lore", "What Is the Warpstorm? The Dark Heart of the Universe", 54, "/what-is-the-warpstorm/",
  "WS-09-what-is-the-warpstorm.jpg",
  "A vast violet and turquoise storm rift tearing open space at the edge of the galaxy",
  "Et enormt, sitrende rift i rummet: en violet og turkis tågestorm med lyn af energi, der vrider stjernerne omkring sig. En lille flåde af silhuet-rumskibe i forgrunden giver fornemmelse af skalaen. Det er sitets hovedmotiv.",
  "A colossal cosmic storm rift tearing open space at the edge of the galaxy: a swirling nebula of deep violet and electric turquoise, laced with branching lightning of raw energy, its gravity visibly bending the starlight around it. In the lower foreground, a tiny fleet of dark, angular silhouetted starships approaches, emphasising the immense scale. Ominous, awe-inspiring, wide cinematic composition.",
  "art"),
 (10, "Lore", "Warp Travel Explained: Routes, Storms and Lost Ships", 53, "/warp-travel-explained/",
  "WS-10-warp-travel-explained.jpg",
  "An ancient beacon station pulsing light through swirling energy currents as a ship follows it",
  "En ældgammel, enorm fyrtårnsstation (beacon), der sender turkise lysimpulser ud gennem hvirvlende violette energistrømme. Et enkelt skib følger impulserne. I baggrunden flimrer stormen og får signalet til at svækkes.",
  "An ancient, colossal beacon station floating in a dimension of swirling violet energy currents, like a lighthouse in a cosmic fog. It emits concentric pulses of turquoise light that ripple outward through the currents. A single battered starship follows the pulses along a faint glowing route. In the distance the storm surges, distorting and weakening the outermost pulses. Eerie, lonely atmosphere.",
  "art"),
 (11, "Lore", "The Fractured Factions of the Warpstorm", 47, "/chaotic-factions/",
  "WS-11-chaotic-factions.jpg",
  "Three factions of the Warpstorm: Industrial Zealots, Void Nomads and Corrupt Cults",
  "Ét billede delt i tre lodrette paneler med fælles stormhimmel: (1) Industrial Zealots: en forge-præst i tung industridragt foran glødende smelteovne, med rust, røg og kobberlys. (2) Void Nomads: lappede, sammenflikkede rumskibe og en pilot i frakke og beskyttelsesbriller. (3) Corrupt Cults: en hætteklædt kultist, der løfter en glødende turkis relikvie, med ritualsymboler (abstrakte, ingen kendte ikoner).",
  "A triptych concept art piece: one wide image divided into three vertical panels that share a single storm-lit sky. Left panel: an Industrial Zealot forge-priest in heavy industrial robes with mechanical augmentations, standing before roaring smelting furnaces, rust, smoke and copper-orange light. Middle panel: Void Nomads, a pilot in a long patched coat and goggles in front of a patchwork starship cobbled together from mismatched hull plates, cool teal light. Right panel: a hooded Corrupt Cult mystic raising a glowing turquoise relic, abstract ritual geometry floating around them, violet light. Each faction clearly distinct in colour and silhouette.",
  "art"),
 (12, "Lore", "7 Lost Expeditions Into the Warpstorm", 50, "/lost-expedition-stories/",
  "WS-12-lost-expedition-stories.jpg",
  "A rusted, crewless starship drifting at the edge of the Warpstorm",
  "Et forladt, rustent rumskib driver i yderkanten af stormen. Skroget er dækket af rust og huller, og nogle få vinduer lyser svagt, selvom der ikke er nogen besætning. Stormen gløder violet og turkis bag det.",
  "A derelict, crewless starship drifting silently at the edge of a violet and turquoise cosmic storm. Its long industrial hull is eaten by rust, with torn plating, dangling cables and frozen debris trailing behind it. A few portholes still glow faintly, as if something is still aboard. Lonely, haunting, ghost-ship atmosphere, the storm lighting the hull from behind.",
  "art"),
 (13, "Workbench (ny)", "How to Magnetize Warhammer Models: A Beginner's Guide", 215, "/how-to-magnetize-warhammer-models/",
  "WS-13-how-to-magnetize-miniatures.jpg",
  "Small neodymium magnets, a pin vise and a miniature arm with a magnet in the shoulder joint",
  "Makronærbillede: små sølvfarvede neodym-skivemagneter, en pin vise (håndbor) og en umalet miniaturearm med en magnet limet ind i skulderleddet. Kroppen med den modsvarende magnet ligger ved siden af. En prik maling markerer polariteten.",
  "Macro photograph on a hobby desk: a handful of tiny shiny silver neodymium disc magnets, a pin vise hand drill with a fine bit, and an unpainted grey plastic miniature arm holding a weapon, with a magnet glued flush into its shoulder socket. The matching torso with its own magnet lies next to it, ready to snap together. A small dot of red paint marks the polarity on one magnet.",
  "photo"),
 (14, "Workbench (ny)", "How to Base Miniatures: Textures, Tufts and Rims", 216, "/how-to-base-miniatures/",
  "WS-14-how-to-base-miniatures.jpg",
  "Row of miniature bases showing each step from bare plastic to texture, drybrush and tufts",
  "En række af fem runde miniaturefodstykker, der viser hvert trin fra venstre mod højre: bar sort plast, teksturpasta, mørk grundfarve, drybrush med lysere toner og til sidst færdig med græstotter og malet kant. En gammel pensel og en pot teksturpasta ved siden af.",
  "A neat row of five round 32mm miniature bases on a dark desk, showing the basing process step by step from left to right: bare black plastic; covered in grey texture paste; painted dark brown; drybrushed in two lighter earth tones; finished with two small grass tufts and a crisp black painted rim. An old brush and an open pot of texture paste sit behind the row. Even, clear lighting on the bases.",
  "photo"),
 (15, "Workbench (ny)", "How to Strip Paint from Miniatures (Plastic, Resin and Metal)", 217, "/how-to-strip-paint-from-miniatures/",
  "WS-15-how-to-strip-paint-from-miniatures.jpg",
  "Miniatures soaking in a jar of paint stripper next to a toothbrush, gloves and a stripped model",
  "En glaskrukke med låg, hvor nogle malede miniaturer ligger i blød i en klar væske. Ved siden af ligger en gammel tandbørste, et par nitrilhandsker og en miniature, der er renset helt ned til grå plast, ved siden af en med gammel, tyk maling (før/efter).",
  "A glass jar with a lid on a dark workbench, with a few painted miniatures soaking in clear liquid, flakes of old paint floating loose. Beside it: an old toothbrush with paint residue, a pair of blue nitrile gloves, and a before/after pair of identical original sci-fi miniatures, one covered in thick, messy old paint, the other stripped clean back to grey plastic. Practical, well-lit workshop scene.",
  "photo"),
]

doc = SimpleDocTemplate(sys.argv[1], pagesize=A4, leftMargin=18*mm, rightMargin=18*mm,
                        topMargin=16*mm, bottomMargin=16*mm,
                        title="Warpstorm – illustrationsbrief", author="Warpstorm")
s = []
s.append(Paragraph("Warpstorm – illustrationsbrief", h1))
s.append(Paragraph("Featured images til 15 artikler på warpstorm.online · 28. november 2026", small))
s.append(Spacer(1, 6))
s.append(Paragraph("Sådan bruges dokumentet", h2))
s.append(Paragraph("Hver illustration har en færdig prompt på engelsk, som kopieres direkte ind i Gemini. Prompten består af tre dele i "
                   "rækkefølge: <b>Motiv</b> + <b>Stil</b> (foto eller lore-kunst, se nedenfor) + <b>Undgå</b>. Den fulde tekst står "
                   "samlet under hver illustration, så du ikke behøver sætte noget sammen selv.", body))
spec = [
 [Paragraph("Format", lab), Paragraph("Liggende 16:9. Mindst 1600 × 900 px (gerne 1920 × 1080). JPG eller PNG.", cell)],
 [Paragraph("Filnavn", lab), Paragraph("Gem hvert billede med filnavnet i brief'et (fx <font face='DVM'>WS-01-glowing-plasma-effects.jpg</font>). "
                                        "Så kan billederne automatisk kobles til den rigtige artikel.", cell)],
 [Paragraph("Komposition", lab), Paragraph("Hovedmotivet skal være i midten. Temaet beskærer featured images til både 16:9 og "
                                            "kvadrat, så der skal være luft i siderne.", cell)],
 [Paragraph("Workbench", lab), Paragraph("Realistisk hobbyfotografi (nr. 1–8 og 13–15).", cell)],
 [Paragraph("Lore", lab), Paragraph("Malerisk sci-fi-konceptkunst i sitets eget univers (nr. 9–12).", cell)],
 [Paragraph("Palet", lab), Paragraph("Sort-violet baggrund #0b0710 · violet #8a3ffc / #b14aee · turkis glød #00f0ff · kobber #c46d3e "
                                      "(fra sitets Dark Industrial-CSS).", cell)],
 [Paragraph("Bagefter", lab), Paragraph("Læg billederne i en mappe (Drive eller her i chatten), så uploader jeg dem, sætter alt-tekst "
                                         "og gør dem til featured image på de rigtige indlæg.", cell)],
]
t = Table(spec, colWidths=[28*mm, 146*mm])
t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                       ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#e2d9ec")),
                       ("BOTTOMPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 4)]))
s.append(t)
s.append(Paragraph("Stil-blok A – Workbench (foto)", h2))
s.append(Paragraph(STYLE_PHOTO, mono))
s.append(Paragraph("Stil-blok B – Lore (konceptkunst)", h2))
s.append(Paragraph(STYLE_ART, mono))
s.append(Paragraph("Undgå (gælder alle billeder)", h2))
s.append(Paragraph(NEG, mono))
s.append(Paragraph("<b>Hvorfor:</b> Warpstorm er en uofficiel fanside. Games Workshops designs og ikoner er beskyttet, så alle "
                   "figurer, skibe og symboler skal være originale. Hvis Gemini alligevel laver noget, der ligner en Space Marine, "
                   "så generér igen.", small))

s.append(Paragraph("Oversigt", h2))
rows = [[Paragraph("<b>#</b>", cell), Paragraph("<b>Artikel</b>", cell), Paragraph("<b>Filnavn</b>", cell), Paragraph("<b>Stil</b>", cell)]]
for it in items:
    rows.append([Paragraph(str(it[0]), cell), Paragraph(it[2], cell),
                 Paragraph("<font face='DVM' size='7.5'>%s</font>" % it[5], cell),
                 Paragraph("Foto" if it[9] == "photo" else "Lore-kunst", cell)])
ot = Table(rows, colWidths=[8*mm, 82*mm, 64*mm, 20*mm], repeatRows=1)
ot.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ece4f8")),
                        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#faf8fd")]),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("TOPPADDING", (0, 0), (-1, -1), 3)]))
s.append(ot)

for it in items:
    nr, grp, title, pid, url, fil, alt, dk, en, st = it
    style = STYLE_PHOTO if st == "photo" else STYLE_ART
    s.append(PageBreak())
    s.append(Paragraph("%02d · %s" % (nr, title), h1))
    s.append(Paragraph("%s · indlæg-ID %d · warpstorm.online%s" % (grp, pid, url), small))
    s.append(Spacer(1, 6))
    meta = [[Paragraph("Filnavn", lab), Paragraph("<font face='DVM'>%s</font>" % fil, cell)],
            [Paragraph("Format", lab), Paragraph("16:9 liggende, mindst 1600 × 900 px", cell)],
            [Paragraph("Stil", lab), Paragraph("A – realistisk hobbyfoto" if st == "photo" else "B – lore-konceptkunst", cell)],
            [Paragraph("Alt-tekst", lab), Paragraph(alt, cell)]]
    mt = Table(meta, colWidths=[28*mm, 146*mm])
    mt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#e2d9ec")),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 4)]))
    s.append(mt)
    s.append(Paragraph("Motiv (dansk beskrivelse)", h2))
    s.append(Paragraph(dk, body))
    s.append(Paragraph("Færdig prompt til Gemini (kopiér hele boksen)", h2))
    s.append(Paragraph("%s %s Wide 16:9 landscape composition with the main subject centred. %s" % (en, style, NEG), mono))

def foot(c, d):
    c.saveState(); c.setFont("DV", 7.5); c.setFillColor(MUTED)
    c.drawString(18*mm, 9*mm, "Warpstorm – illustrationsbrief")
    c.drawRightString(A4[0]-18*mm, 9*mm, "Side %d" % d.page); c.restoreState()

doc.build(s, onFirstPage=foot, onLaterPages=foot)
print("ok")
