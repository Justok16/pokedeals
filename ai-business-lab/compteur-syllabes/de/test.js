// Kontrollen der deutschen Silbentrennung (de/silben.js) und des Reimwörterbuchs (de_reime/reime.js).
//   node de/test.js
"use strict";
const fs = require("fs"), path = require("path");
const S = require("./silben.js");
S.laden(require("./silben_daten.js"));
const R = require("../de_reime/reime.js");
R.laden(require("../de_reime/reime_dict.js"));
let ok = 0, ko = 0;
function pruefe(bed, text) { if (bed) ok++; else { ko++; console.log("FEHLER", text); } }

// 1. Wörter: Sprechsilben (·) und Trennstellen (-). Viele Beispiele stammen aus dem Amtlichen Regelwerk 2024, §§ 84–90.
const FAELLE = `Bauer Bau·er Bau-er, Eier Ei·er Ei-er, steuern steu·ern steu-ern, naiv na·iv na-iv, Museum Mu·se·um Mu-se-um, individuell in·di·vi·du·ell in-di-vi-du-ell, europäische eu·ro·pä·i·sche eu-ro-pä-i-sche, Ruine Ru·i·ne Ru-i-ne, national na·tio·nal na-ti-o-nal, Familien Fa·mi·lien Fa-mi-li-en, Haustür Haus·tür Haus-tür, Befund Be·fund Be-fund, ehrlich ehr·lich ehr-lich, Abend A·bend Abend, Kleie Klei·e Kleie, Juliabend Ju·li·a·bend Ju-li-abend, Biomüll Bi·o·müll Bio-müll, Sprecherziehung Sprech·er·zie·hung Sprech-er-zie-hung, Heimweg Heim·weg Heim-weg, Schulhof Schul·hof Schul-hof, Weekend Week·end Week-end, Entwurf Ent·wurf Ent-wurf, Ertrag Er·trag Er-trag, Verlust Ver·lust Ver-lust, Diagramm Di·a·gramm Dia-gramm, Reprint Re·print Re-print, synchron syn·chron syn-chron, Programm Pro·gramm Pro-gramm, Attraktion At·trak·tion At-trak-ti-on, komplett kom·plett kom-plett, Instanz In·stanz In-stanz, Gräuel Gräu·el Gräu-el, Folien Fo·li·en Fo-li-en, freuen freu·en freu-en, Knäuel Knäu·el Knäu-el, kleiig klei·ig klei-ig, Laien Lai·en Lai-en, Manien Ma·ni·en Ma-ni-en, reell re·ell re-ell, Spion Spi·on Spi-on, Auge Au·ge Au-ge, Brezel Bre·zel Bre-zel, Hexe He·xe He-xe, beißen bei·ßen bei-ßen, Reihe Rei·he Rei-he, Training Trai·ning Trai-ning, traurig trau·rig trau-rig, neidisch nei·disch nei-disch, Heimat Hei·mat Hei-mat, Eltern El·tern El-tern, Garbe Gar·be Gar-be, Hopfen Hop·fen Hop-fen, rosten ros·ten ros-ten, Wüste Wüs·te Wüs-te, leugnen leug·nen leug-nen, singen sin·gen sin-gen, sinken sin·ken sin-ken, sitzen sit·zen sit-zen, Städte Städ·te Städ-te, Bagger Bag·ger Bag-ger, Welle Wel·le Wel-le, Komma Kom·ma Kom-ma, rennen ren·nen ren-nen, Pappe Pap·pe Pap-pe, müssen müs·sen müs-sen, Drittel Drit·tel Drit-tel, zänkisch zän·kisch zän-kisch, Achtel Ach·tel Ach-tel, Rechner Rech·ner Rech-ner, bergig ber·gig ber-gig, widrig wid·rig wid-rig, eifrig eif·rig eif-rig, Armut Ar·mut Ar-mut, freundlich freund·lich freund-lich, sechste sechs·te sechs-te, impfen imp·fen imp-fen, Karpfen Karp·fen Karp-fen, dunkle dunk·le dunk-le, knusprig knusp·rig knusp-rig, Kanzler Kanz·ler Kanz-ler, lachen la·chen la-chen, waschen wa·schen wa-schen, Deutsche Deut·sche Deut-sche, Saphir Sa·phir Sa-phir, Myrrhe Myr·rhe Myr-rhe, Fashion Fa·shion Fa-shion, Zither Zi·ther Zi-ther, blicken bli·cken bli-cken, Zucker Zu·cker Zu-cker, noble no·ble no-ble, Zyklus Zy·klus Zy-klus, Magnet Ma·gnet Ma-gnet, Februar Fe·bru·ar Fe-bru-ar, Hydrant Hy·drant Hy-drant, Arthritis Ar·thri·tis Ar-thri-tis, hinauf hin·auf hin-auf, heran her·an her-an, darum dar·um dar-um, warum war·um war-um, Chrysantheme Chry·san·the·me Chry-san-the-me, Hektar Hekt·ar Hekt-ar, Helikopter He·li·ko·pter He-li-ko-pter, interessant in·ter·es·sant in-ter-es-sant, Linoleum Li·no·le·um Li-no-le-um, Pädagogik Pä·da·go·gik Pä-da-go-gik, Silbentrennung Sil·ben·tren·nung Sil-ben-tren-nung, Kiste Kis·te Kis-te, Fenster Fens·ter Fens-ter, Nation Na·tion Na-ti-on, Schifffahrt Schiff·fahrt Schiff-fahrt, Treue Treu·e Treue, Ofen O·fen Ofen, Idee I·dee Idee, Ideen I·de·en Ide-en, Theater The·a·ter The-a-ter, Familie Fa·mi·lie Fa-mi-lie, Liebe Lie·be Lie-be, Herz Herz Herz, Sonnenschein Son·nen·schein Son-nen-schein, Geburtstag Ge·burts·tag Ge-burts-tag, Weihnachten Weih·nach·ten Weih-nach-ten, Wochenende Wo·chen·en·de Wo-chen-en-de, Erdbeere Erd·bee·re Erd-bee-re, Rhythmus Rhyth·mus Rhyth-mus, Häuschen Häus·chen Häus-chen, beinhalten be·in·hal·ten be-in-hal-ten, Erdöl Erd·öl Erd-öl, gegenüber ge·gen·ü·ber ge-gen-über, Pullover Pul·lo·ver Pul-lo-ver, online on·line on-line, Computer Com·pu·ter Com-pu-ter, Toilette Toi·let·te To-i-let-te, Studium Stu·dium Stu-di-um, sozial so·zial so-zi-al, Radio Ra·dio Ra-dio, Biologie Bi·o·lo·gie Bio-lo-gie, Melodien Me·lo·di·en Me-lo-di-en, Ferien Fe·ri·en Fe-ri-en, Quatsch Quatsch Quatsch, bequem be·quem be-quem, Zoo Zoo Zoo, Chaos Cha·os Cha-os, Schmetterling Schmet·ter·ling Schmet-ter-ling, Eichhörnchen Eich·hörn·chen Eich-hörn-chen, Kartoffelsalat Kar·tof·fel·sa·lat Kar-tof-fel-sa-lat, Donaudampfschifffahrt Do·nau·dampf·schiff·fahrt Do-nau-dampf-schiff-fahrt, Mädchen Mäd·chen Mäd-chen, Jacke Ja·cke Ja-cke, backen ba·cken ba-cken, Strophe Stro·phe Stro-phe, Apfel Ap·fel Ap-fel, Katze Kat·ze Kat-ze, Tasse Tas·se Tas-se, Schule Schu·le Schu-le, Lehrer Leh·rer Leh-rer, Wasser Was·ser Was-ser, Mutter Mut·ter Mut-ter, Vater Va·ter Va-ter, Kinder Kin·der Kin-der, Fahrrad Fahr·rad Fahr-rad, Spaghetti Spa·ghet·ti Spa-ghet-ti, Banane Ba·na·ne Ba-na-ne, Ameise A·mei·se Amei-se, Igel I·gel Igel, Ufer U·fer Ufer, Esel E·sel Esel`;
for (const f of FAELLE.split(",")) {
  const [w, silben, trenn] = f.trim().split(" ");
  const r = S.wort(w);
  pruefe(S.silbenform(r) === silben && S.trennform(r) === trenn, w + ": erwartet " + silben + " / " + trenn + ", erhalten " + S.silbenform(r) + " / " + S.trennform(r));
  pruefe(r.n === silben.split("·").length, w + ": Silbenzahl " + r.n);
}

// 2. Regeln, die die Seite erklärt
const regel = (w, t) => { const x = S.trennform(S.wort(w)); pruefe(x === t, "Regel " + w + ": " + x + " statt " + t); };
regel("Zucker", "Zu-cker");      // ck bleibt zusammen (§ 88)
regel("Kiste", "Kis-te");        // st wird getrennt (§ 87)
regel("Abend", "Abend");         // einzelner Vokal am Anfang (§ 84 E1)
regel("Treue", "Treue");         // … und am Ende
regel("Schifffahrt", "Schiff-fahrt"); // Fuge (§ 85)
regel("gegenüber", "ge-gen-über");
pruefe(S.wort("Abend").n === 2 && S.wort("Treue").n === 2 && S.wort("Idee").n === 2, "einzelner Vokal zählt als Silbe");
pruefe(S.wort("Nation").n === 2 && S.trennform(S.wort("Nation")) === "Na-ti-on", "Nation: 2 Silben, Trennung Na-ti-on");
pruefe(S.wort("Herz").trenn.length === 0, "einsilbig: keine Trennstelle");
// Groß- und Kleinschreibung bleiben erhalten
pruefe(S.silbenform(S.wort("SILBENTRENNUNG")) === "SIL·BEN·TREN·NUNG", "Großbuchstaben");
// Bindestrich-Wörter
const em = S.wort("E-Mail-Adresse");
pruefe(em.n === 5 && S.trennform(em).startsWith("E-Mail-"), "E-Mail-Adresse: " + em.n + " " + S.trennform(em));
// Wörter ohne Vokal zählen nicht
pruefe(S.wort("km").n === 0 && S.wort("Pst").n === 0, "ohne Vokal: 0 Silben");

// 3. Zeilen und Texte
const zeilen = [["Ich weiß nicht, was soll es bedeuten,", 9], ["Dass ich so traurig bin;", 6], ["Ein Märchen aus uralten Zeiten,", 9],
  ["Das kommt mir nicht aus dem Sinn.", 7], ["Wer reitet so spät durch Nacht und Wind?", 9], ["Es ist der Vater mit seinem Kind;", 9],
  ["", 0], ["123 456", 0], ["Silbentrennung", 4]];
for (const [z, n] of zeilen) { const g = S.zeile(z).gesamt; pruefe(g === n, "Zeile „" + z + "“: " + g + " statt " + n); }
const t = S.text("Liebe Grüße\n\nHerz und Schmerz");
pruefe(t.gesamt === 7 && t.woerter === 5 && t.zeilen.length === 3, "Text: " + t.gesamt + " Silben, " + t.woerter + " Wörter");
pruefe(S.name(1) === "einsilbig" && S.name(3) === "dreisilbig" && S.name(12) === "12-silbig", "Bezeichnungen");

// 4. Ohne Daten (Muster nicht geladen) arbeitet der Kern mit den Silbenregeln allein
delete require.cache[require.resolve("./silben.js")];
const Roh = require("./silben.js");
pruefe(!Roh.geladen() && Roh.trennform(Roh.wort("Kiste")) === "Kis-te" && Roh.wort("Abend").n === 2, "Kern ohne Daten: Silbenregeln");

// 5. Genauigkeit (gemessen von make_ausnahmen.js gegen das Wiktionary, Regeln ohne Wörterbuch)
const st = JSON.parse(fs.readFileSync(path.join(__dirname, "silben_stat.json"), "utf8"));
pruefe(st.stichprobe.n === 300 && st.stichprobe.trenn / 300 >= 0.95 && st.stichprobe.silben / 300 >= 0.97, "Stichprobe 300: " + st.stichprobe.trenn + " / " + st.stichprobe.silben);
pruefe(st.regeln_trenn_liste >= 95 && st.regeln_silben_liste >= 97, "Wortliste: " + st.regeln_trenn_liste + " / " + st.regeln_silben_liste);

// 6. Reime: reine und unreine Reime, keine Reime
const k = w => (R.lesarten(w)[0] || {}).k;
for (const [a, b] of [["Herz", "Schmerz"], ["Wind", "Kind"], ["Arm", "warm"], ["Meer", "mehr"], ["leer", "schwer"], ["Rose", "Hose"],
  ["Liebe", "Diebe"], ["bin", "Sinn"], ["Nacht", "Macht"], ["Zeit", "weit"], ["Hand", "Land"], ["Tag", "sag"], ["Mond", "wohnt"], ["Traum", "Baum"]])
  pruefe(k(a) && k(a) === k(b), "reiner Reim " + a + " – " + b + ": " + k(a) + " / " + k(b));
for (const [a, b] of [["Glück", "Blick"], ["Freude", "Seide"], ["Höhle", "Seele"], ["bedeuten", "Zeiten"], ["Bären", "Beeren"]])
  pruefe(k(a) !== k(b) && R.naheForm(k(a)) === R.naheForm(k(b)), "unreiner Reim " + a + " – " + b);
for (const [a, b] of [["Staat", "statt"], ["Liebe", "Leben"], ["Herz", "Herr"], ["Sonne", "Sohne"]])
  pruefe(k(a) !== k(b) && R.naheForm(k(a)) !== R.naheForm(k(b)), "kein Reim " + a + " – " + b);
// Ergebnisse: nach Silben geordnet, ohne das Wort selbst und ohne identische Reime
const herz = R.reine(k("Herz"), "Herz");
pruefe(herz[0].n === 1 && herz[0].woerter[0] === "Schmerz", "Herz: zuerst Schmerz (" + herz[0].woerter[0] + ")");
pruefe(herz.every((g, i) => !i || g.n > herz[i - 1].n), "Gruppen nach Silbenzahl aufsteigend");
pruefe(!herz.some(g => g.woerter.some(w => /herz$/i.test(w))), "keine identischen Reime (…herz)");
pruefe(R.unreine(k("Glück"), "Glück").includes("Blick"), "Glück: Blick bei den unreinen Reimen");
// Unbekannte Zusammensetzung: über das letzte bekannte Wortteil
const abg = R.ableiten("Liebeskummerherz");
pruefe(abg && abg.basis.w === "Herz", "Liebeskummerherz → Herz");
pruefe(R.ableiten("xyzqvb") === null && R.lesarten("xyzqvb").length === 0, "unbekanntes Wort ohne bekannte Endung");
pruefe(R.lesarten("HERZ").length > 0 && R.lesarten(" Herz ").length > 0, "Eingabe säubern");
// Grobe Wörter stehen nicht im Reimwörterbuch (geschlossene Liste)
for (const w of ["ficken", "Arschloch", "Hure", "Titten", "Fotze", "Neger", "Schlampe", "Kanake", "Hurensohn", "Wichser", "verarschen", "Scheiße"])
  pruefe(R.lesarten(w).length === 0, "grobes Wort im Wörterbuch: " + w);
pruefe(R.woerter > 90000, "Größe des Reimwörterbuchs: " + R.woerter);

// 7. Seiten „Reime auf …“: dieselben Reime wie das Werkzeug, ASCII-Adressen
const seiten = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "de_reime", "reime_seiten.json"), "utf8")).seiten;
pruefe(seiten.length >= 100 && seiten.length <= 400, "Anzahl der Seiten: " + seiten.length);
// Seiten aus seiten_liste.txt zeigen bis zu 40 Reime je Gruppe, die nach Häufigkeit ergänzten (seiten_auto.txt) bis zu 30.
const automatisch = new Set(fs.readFileSync(path.join(__dirname, "..", "de_reime", "seiten_auto.txt"), "utf8").split("\n")
  .filter(l => !l.startsWith("#")).join(" ").split(/\s+/).filter(Boolean));
const reimeGesehen = new Set();
const slugs = new Set();
for (const p of seiten) {
  pruefe(/^[a-z0-9]+$/.test(p.slug) && !slugs.has(p.slug), "Adresse " + p.slug);
  slugs.add(p.slug);
  const g = R.reine(p.reim, p.wort);
  pruefe(p.gesamt >= 15 && p.gesamt === R.anzahl(g) && JSON.stringify(p.gruppen.map(x => x.woerter)) === JSON.stringify(g.map(x => x.woerter.slice(0, automatisch.has(p.wort) ? 30 : 40))),
    "Seite " + p.wort + ": Reime wie im Werkzeug");
  if (automatisch.has(p.wort)) pruefe(!reimeGesehen.has(p.reim), "ergänzte Seite " + p.wort + ": nur eine je Reim");
  reimeGesehen.add(p.reim);
}
pruefe(slugs.has("fuss") && slugs.has("traeumen") && slugs.has("gross") && slugs.has("heiss"), "Umlaute und ß in den Adressen: ä→ae, ö→oe, ü→ue, ß→ss");

console.log(ok + " Kontrollen bestanden, " + ko + " fehlgeschlagen");
process.exit(ko ? 1 : 0);
