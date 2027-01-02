/* Controlli del rimario italiano: node it_rime/test.js
   Le parole con un accento scritto all'interno (àncora, princìpi) indicano quale lettura si vuole provare:
   quella lettura deve esistere nei dati. */
"use strict";
var path = require("path");
var R = require(path.join(__dirname, "rimario.js"));
var dati = require(path.join(__dirname, "rime_dict.js")).RIME_DATI;
R.carica(dati);

var ok = 0, ko = 0;
function controlla(cond, msg) { if (cond) ok++; else { ko++; console.log("ERRORE: " + msg); } }
var SENZA = { "à": "a", "è": "e", "é": "e", "ì": "i", "ò": "o", "ó": "o", "ù": "u" };

// Lettura di una parola: con accento interno scritto → quella precisa (deve essere nei dati); altrimenti la prima.
function L(w, ancheIgnota) {
  var i, k = -1, nuda = "";
  for (i = 0; i < w.length; i++) {
    if (SENZA[w[i]] && i < w.length - 1) { k = i; nuda += SENZA[w[i]]; } else nuda += w[i];
  }
  if (k >= 0) {
    var l = R.letturaLibera(nuda, k);
    if (!l || (!l.noto && !ancheIgnota)) { controlla(false, "lettura assente dai dati: " + w); return null; }
    return l;
  }
  var ls = R.letture(w);
  if (!ls.length || (!ls[0].noto && !ancheIgnota)) { controlla(false, "parola assente dai dati: " + w); return null; }
  return ls[0];
}
function rimano(a, b, ign) { var x = L(a, ign), y = L(b, ign); return !!x && !!y && x.chiave === y.chiave; }

/* 1. Coppie che rimano (rima perfetta) */
("amore cuore|amore dolore|cuore fiore|vita smarrita|oscura paura|dura paura|morte forte|sole parole|mare amare|cielo gelo|" +
 "luna fortuna|notte botte|giorno ritorno|mondo profondo|stella bella|fiore colore|vento momento|mano lontano|strada rugiada|" +
 "viaggio coraggio|bellezza tristezza|speranza distanza|pace tace|voce croce|donna gonna|mamma fiamma|figlio consiglio|amico antico|" +
 "natale speciale|estate patate|inverno eterno|primavera sera|canzone emozione|poesia fantasia|pensiero sentiero|ricordo accordo|" +
 "sorriso paradiso|bambino giardino|scuola parola|lavoro tesoro|festa testa|niente gente|bene catene|male sale|bello fratello|" +
 "grande mutande|vero sincero|storia memoria|destino cammino|follia magia|nostalgia allegria|ragione passione|signore onore|" +
 "oro coro|domani mani|anni panni|vino mattino|rosa cosa|sposa rosa|pensione stazione|sorella stella|città libertà|" +
 "verità felicità|perché caffè|così lunedì|più giù|papà sarà|età metà|virtù tribù|andrò però|parlerò falò|cantò però|" +
 "tavolo diavolo|tavolo cavolo|facile gracile|utile inutile|ridere sorridere|credere cedere|lèggere reggere|" +
 "anima magnanima|lacrime strappalacrime|magico tragico|povero ricovero|" +
 "abile stabile|amabile adorabile|possibile terribile|bellissimo grandissimo|capitàno lontano|" +
 "suono sono|suono perdono|uomo duomo|scuola suola|piede fede|ieri pensieri|fiume lume|guida sfida|pieno sereno|" +
 "acqua sciacqua|specie fece|camicie felice|bugie poesie|farmacia magia|zio mio|dio addio|noi poi|mai guai|lei sei|lui altrui|" +
 "cantare mare|dormire morire|vedere potere|prendere scendere|parlato amato|finito infinito|venuto perduto|andando quando|" +
 "sentimento vento|certamente mente|nazione canzone|professore amore|attrice felice|bontà là|qui lì|tu più")
  .split("|").forEach(function (c) {
    var p = c.split(" ");
    controlla(rimano(p[0], p[1]), "dovrebbero rimare: " + c + " (" + (L(p[0], true) || {}).chiave + " / " + (L(p[1], true) || {}).chiave + ")");
  });

/* 2. Coppie che NON rimano, anche se finiscono con le stesse lettere */
("tavolo solo|àncora ora|ancóra àncora|sùbito subìto|sùbito finito|prìncipi princìpi|facile mile|popolo solo|utile gentile|" +
 "medico amico|magico antico|numero sincero|povero vero|ridere vedere|credere potere|lèggere piacere|leggère lèggere|prendere tenere|" +
 "anima rima|lacrime prime|macchina cucina|musica amica|pagina regina|fabbrica fatica|lettera sera|camera primavera|" +
 "isola parola|regola scuola|nuvola viola|tavola parola|scatola stola|bambola sola|cantano mano|parlano lontano|vedono dono|" +
 "abile mobile|stabile nobile|possibile mile|perdono vèndono|capitàno càpitano|desidèri desìderi|cómpito compìto|" +
 "città vita|papà papa|però pero|metà meta|perché perche|farò faro|amò amo|parlò parlo|" +
 "balìa bàlia|regìa règia|farmacia camicia|magia spiaggia|bugia grigia|poesia malesia|zio bacio|mio premio|" +
 "amore amaro|cuore cure|sole sale|vita vite|canto vento|stella colla|notte nette|mare more|piano pieno|suono sano|" +
 "tendìne tèndine|turbìne tùrbine|nettàre nèttare|altèro àltero|seguìto sèguito|ambìto àmbito|violà viola")
  .split("|").forEach(function (c) {
    var p = c.split(" ");
    controlla(!rimano(p[0], p[1], true), "NON dovrebbero rimare: " + c);
  });

/* 3. Tipo di parola: tronca, piana, sdrucciola, bisdrucciola, monosillabo */
var TIPI = {
  tronca: "città libertà verità felicità perché così papà caffè virtù tribù però andrò parlerò cantò finì lunedì potrei andai eroi altrui colui bontà gioventù metà età sarà farò",
  piana: "amore cuore vita mare sole luna cielo notte giorno mondo stella fiore vento mano casa terra strada viaggio dolore bellezza speranza paura guerra pace morte donna uomo mamma madre padre figlio amico natale estate inverno primavera pioggia neve fuoco acqua luce voce canzone poesia parole silenzio pensiero ricordo sorriso bambino scuola lavoro festa niente bene male bello grande storia destino fortuna follia magia farmacia",
  sdrucciola: "tavolo anima lacrime musica facile utile popolo medico magico numero povero ridere credere leggere prendere macchina pagina fabbrica lettera camera isola regola nuvola tavola scatola bambola cantano parlano vedono abile stabile possibile bellissimo ultimo ottimo zucchero albero angelo attimo secolo spirito sabato domenica",
  bisdrucciola: "abitano telefonano dimenticano meritano visitano càpitano portamelo",
  monosillabo: "re tre me te tu noi voi lui lei più giù già qui qua mai poi blu su no sì là"
};
Object.keys(TIPI).forEach(function (t) {
  TIPI[t].split(" ").forEach(function (w) { var l = L(w); controlla(l && l.tipo === t, w + " dovrebbe essere " + t + ", trovato " + (l && l.tipo)); });
});

/* 4. Divisione in sillabe e sillaba tonica (la tonica in maiuscolo) */
("a-MO-re|CUO-re|TA-vo-lo|cit-TÀ|per-CHÉ|far-ma-CI-a|po-e-SI-a|pa-U-ra|a-IUO-la|MI-o|ZI-o|vi-A-le|ma-E-stro|po-E-ta|" +
 "pa-E-se|le-O-ne|AC-qua|PIOG-gia|fa-MI-glia|fi-NE-stra|SCUO-la|pen-SIE-ro|si-LEN-zio|STO-ria|ma-TE-ria|me-MO-ria|" +
 "bel-LIS-si-mo|te-LE-fo-no|au-to-MO-bi-le|A-ni-ma|LA-cri-me|MU-si-ca|fe-li-ci-TÀ|u-ni-ver-si-TÀ|ca-pi-TA-no|" +
 "de-si-DE-rio|im-pos-SI-bi-le|ra-pi-da-MEN-te|na-ZIO-ne|e-mo-ZIO-ne|BA-cio|fi-GLIO-lo|GIU-sto|buo-na-NOT-te|" +
 "ar-co-ba-LE-no|pri-ma-VE-ra|PIU|QUI|MIEI|BUOI|GUAI|cir-CUI-to|ZI-i|i-DE-a|e-RO-e|a-E-re-o|LI-ne-a|o-CE-a-no")
  .split("|").forEach(function (c) {
    var w = c.replace(/-/g, "").toLowerCase(), l = L(w === "piu" ? "più" : w);
    var visto = l ? l.sillabe.map(function (s, i) { return i === l.tonica ? s.toUpperCase() : s; }).join("-") : "?";
    controlla(visto === (w === "piu" ? "PIÙ" : c), "sillabe di " + w + ": atteso " + c + ", trovato " + visto);
  });

/* 5. Terminazione di rima (dalla vocale tonica) */
("amore ore|cuore ore|suono ono|città a|perché e|tavolo avolo|farmacia ia|specie ece|camicie ice|acqua acqua|pioggia oggia|" +
 "figlio iglio|più u|qui i|può o|aiuola ola|viaggio aggio|scienza enza|coscienza enza|cielo elo|società a|àncora ancora|" +
 "ancóra ora|lui ui|noi oi|europei ei|musica usica|bellissimo issimo|zucchero ucchero|maestro estro|paese ese")
  .split("|").forEach(function (c) { var p = c.split(" "), l = L(p[0]); controlla(l && l.chiave === p[1], "chiave di " + p[0] + ": attesa " + p[1] + ", trovata " + (l && l.chiave)); });

/* 6. Assonanze: stesse vocali dalla tonica, chiave diversa */
("amore sole|amore notte|frasca rimasta|vita cima|mare pane|cielo vento|luna tutta|casa mamma|strada piazza|fiore sole|" +
 "tavolo pascolo|anima pagina|lacrime macchine|musica ultima|ridere vivere|bello vento|grande carne|storia gloria|acqua casa|" +
 "figlio vino|pioggia rosa|lingua prima|sangue grande|bacio gatto|giglio grido|quadro gatto|cuore voce|suono giorno|paura luna|poesia vita")
  .split("|").forEach(function (c) {
    var p = c.split(" "), x = L(p[0]), y = L(p[1]);
    controlla(x && y && R.vocali(x.chiave) === R.vocali(y.chiave), "assonanza attesa: " + c + " (" + (x && R.vocali(x.chiave)) + " / " + (y && R.vocali(y.chiave)) + ")");
  });
("storia gloria|amore dolore").split("|").forEach(function (c) {         // rime perfette: non devono comparire tra le assonanze
  var p = c.split(" "), x = L(p[0]);
  controlla(R.assonanze(x.chiave, p[0]).every(function (v) { return v.p !== p[1]; }), "una rima perfetta è finita tra le assonanze: " + c);
});
controlla(R.assonanze(L("amore").chiave, "amore").some(function (v) { return v.p === "sole"; }), "«sole» manca tra le assonanze di «amore»");
controlla(R.vocali("acqua") === "aa" && R.vocali("oglio") === "oo" && R.vocali("ancia") === "aa" && R.vocali("ingue") === "ie", "vocali senza i e u grafiche");

/* 7. Elenchi di rime: contenuto, ordine, gruppi */
(function () {
  var l = L("amore"), g = R.rime(l.chiave, "amore"), tutte = [], i;
  g.forEach(function (x) { x.parole.forEach(function (v) { tutte.push(v.p); }); });
  ["cuore", "dolore", "fiore", "signore", "colore", "errore", "onore", "professore", "ambasciatore"].forEach(function (w) {
    controlla(tutte.indexOf(w) !== -1, "«" + w + "» manca tra le rime di amore");
  });
  ["amore", "tavolo", "arbore", "sapere", "more "].forEach(function (w) { controlla(tutte.indexOf(w) === -1, "«" + w + "» non deve essere tra le rime di amore"); });
  controlla(tutte.length > 300, "rime di amore: " + tutte.length);
  controlla(g[0].n === 2 && g[0].parole[0].p === "cuore", "primo gruppo: 2 sillabe, «cuore» in testa");
  for (i = 1; i < g.length; i++) controlla(g[i].n > g[i - 1].n, "gruppi in ordine di sillabe");
  g.forEach(function (x) { for (var j = 1; j < x.parole.length; j++) if (x.parole[j].f > x.parole[j - 1].f) { controlla(false, "ordine di frequenza nel gruppo " + x.n); break; } });
  var dup = {}; tutte.forEach(function (w) { dup[w] = (dup[w] || 0) + 1; });
  controlla(Object.keys(dup).every(function (w) { return dup[w] === 1; }), "nessun doppione tra le rime");
  var t = R.rime(L("tavolo").chiave, "tavolo")[0].parole.map(function (v) { return v.p; });
  controlla(t.indexOf("diavolo") !== -1 && t.indexOf("cavolo") !== -1 && t.indexOf("solo") === -1, "rime di tavolo: " + t.join(","));
  controlla(R.rime(L("musica").chiave, "musica").length === 0, "«musica» non ha rime perfette");
  controlla(R.rime(L("sempre").chiave, "sempre").length === 0, "«sempre» non ha rime perfette");
  var c = []; R.rime(L("città").chiave, "città").forEach(function (x) { x.parole.forEach(function (v) { c.push(v.p); }); });
  controlla(c.indexOf("libertà") !== -1 && c.indexOf("papà") !== -1 && c.indexOf("vita") === -1 && c.indexOf("papa") === -1, "rime di città");
})();

/* 8. Parole con più letture, parole senza accento scritto, parole sconosciute */
(function () {
  var a = R.letture("ancora");
  controlla(a.length === 2 && a[0].tipo === "piana" && a[1].tipo === "sdrucciola", "ancora: due letture, la piana prima");
  controlla(R.letture("leggere")[0].tipo === "sdrucciola" && R.letture("subito")[0].tipo === "sdrucciola" && R.letture("capitano")[0].tipo === "piana" &&
    R.letture("viola")[0].chiave === "ola" && R.letture("pagano")[0].tipo === "piana", "letture: prima quella del lemma (lèggere, sùbito, capitàno, viòla, pagàno)");
  controlla(R.letture("principi").length === 2 && R.letture("subito").length === 2 && R.letture("capitano").length === 2, "principi, subito, capitano: due letture");
  controlla(R.letture("amore").length === 1 && R.letture("pesca").length === 1, "amore e pesca: una sola posizione dell'accento");
  var c = R.letture("citta");
  controlla(c.some(function (l) { return l.parola === "città" && l.tipo === "tronca"; }), "«citta» propone «città»");
  controlla(R.letture("perche").some(function (l) { return l.parola === "perché"; }), "«perche» propone «perché»");
  controlla(R.letture("CITTÀ")[0].parola === "città" && R.letture(" Amore! ")[0].parola === "amore", "maiuscole e punteggiatura");
  var s = R.letture("zorbalino")[0];
  controlla(!s.noto && s.tipo === "piana" && s.chiave === "ino", "parola sconosciuta: accento supposto sulla penultima");
  controlla(R.letture("zorbalà")[0].tipo === "tronca" && R.letture("zorbalà")[0].chiave === "a", "parola sconosciuta con accento finale: tronca");
  controlla(R.letture("rallegrar")[0].chiave === "ar" && R.letture("intrai")[0].chiave === "ai", "sconosciute in consonante o in -ai: accento sull'ultima");
  var sd = R.conSillaba("zorbalino", s.sillabe, 1);
  controlla(sd && sd.tipo === "sdrucciola" && sd.chiave === "alino", "l'utente sposta l'accento: zor-BA-li-no");
  var t = R.conSillaba("tavolo", ["ta", "vo", "lo"], 0);
  controlla(t.noto && t.chiave === "avolo", "sillaba scelta = lettura nota");
  controlla(R.letture("") .length === 0 && R.letture("123").length === 0 && R.letture("brr").length === 0, "ingressi vuoti o senza vocali");
})();

/* 9. Terminazioni */
[["-ore", "ore", ""], ["-abile", "abile", ""], ["-zione", "one", "zione"], ["-mente", "ente", "mente"], ["-tà", "a", "tà"],
 ["-ia", "ia", ""], ["-issimo", "issimo", ""], ["-aggio", "aggio", ""], ["-ezza", "ezza", ""], ["-are", "are", ""]].forEach(function (c) {
  var t = R.terminazione(c[0]);
  controlla(t && t.chiave === c[1] && t.filtro === c[2], "terminazione " + c[0] + ": " + JSON.stringify(t));
});
controlla(R.terminazione("-xyzq") === null, "terminazione inesistente");
(function () {
  var t = R.terminazione("-zione"), g = R.rime(t.chiave, "", t.filtro), n = 0, tutte = true;
  g.forEach(function (x) { x.parole.forEach(function (v) { n++; if (!/zione$/.test(v.p)) tutte = false; }); });
  controlla(n > 500 && tutte, "-zione: " + n + " parole, tutte in -zione");
})();

/* 10. Poesie di pubblico dominio: lo schema delle rime deve tornare.
   Per ogni poesia: le parole in fine di verso e lo schema (stessa lettera = stessa rima). Le parole antiche che il
   rimario non conosce (intrai, podestate, avampi…) sono lette con l'accento supposto. */
var POESIE = [
  ["Dante, Inferno I 1-12", "vita oscura smarrita dura forte paura morte trovai scorte intrai punto abbandonai", "ABABCBCDCDED"],
  ["Dante, Inferno III 1-9", "dolente dolore gente fattore podestate amore create duro intrate", "ABABCBCDC"],
  ["Dante, Inferno XV 1-3", "margini aduggia argini", "ABA"],
  ["Dante, Purgatorio I 1-6", "vele ingegno crudele regno purga degno", "ABABCB"],
  ["Dante, Paradiso I 1-3", "move risplende altrove", "ABA"],
  ["Dante, Tanto gentile e tanto onesta pare", "pare saluta muta guardare laudare vestuta venuta mostrare mira core prova mova amore sospira", "ABBAABBACDEEDC"],
  ["Petrarca, Canzoniere I", "suono core errore sono ragiono dolore amore perdono tutto sovente vergogno frutto chiaramente sogno", "ABBAABBACDECDE"],
  ["Petrarca, Canzoniere XXXV", "campi lenti intenti stampi scampi genti spenti avampi piagge tempre altrui selvagge sempre lui", "ABBAABBACDECDE"],
  ["Foscolo, Alla sera 1-8", "quiete vieni liete sereni inquiete meni secrete tieni", "ABABABAB"],
  ["Leopardi, Il sabato del villaggio 1-7", "campagna sole mano viole suole appresta crine", "ABCBBDE"],
  ["Leopardi, A Silvia 1-6", "ancóra mortale splendea fuggitivi limitare salivi", "ABCDED"],
  ["Pascoli, X Agosto 1-8", "tanto tranquilla pianto sfavilla tetto spini insetto rondinini", "ABABCDCD"],
  ["Pascoli, Lavandare 7-10 (rima paese/maggese)", "frasca paese rimasta maggese", "ABCB"],
  ["Carducci, San Martino 1-8", "colli sale maestrale mar borgo tini vini rallegrar", "ABBCDEEC"],
  ["Manzoni, Il cinque maggio 1-12", "immobile sospiro immemore spiro attonita sta simile mortale polvere verrà", "ABCBDEFGHE"]
];
POESIE.forEach(function (p) {
  var parole = p[1].split(" "), schema = p[2], i, j, ch = [];
  controlla(parole.length === schema.length, p[0] + ": numero di versi");
  parole.forEach(function (w) { var l = L(w, true); ch.push(l ? l.chiave : "?" + w); });
  for (i = 0; i < parole.length; i++) for (j = i + 1; j < parole.length; j++) {
    var attesa = schema[i] === schema[j], vista = ch[i] === ch[j];
    controlla(attesa === vista, p[0] + ": «" + parole[i] + "» (" + ch[i] + ") e «" + parole[j] + "» (" + ch[j] + ") " + (attesa ? "dovrebbero rimare" : "non dovrebbero rimare"));
  }
});
// l'assonanza di Lavandare: frasca / rimasta
controlla(L("frasca").chiave !== L("rimasta").chiave && R.vocali(L("frasca").chiave) === R.vocali(L("rimasta").chiave), "Lavandare: frasca/rimasta è un'assonanza");
// «L'infinito» è in endecasillabi sciolti: nessuna rima tra i primi versi
(function () {
  var fine = "colle parte esclude interminati quella quiete poco vento".split(" "), ch = fine.map(function (w) { return L(w, true).chiave; }), i, j, rime = 0;
  for (i = 0; i < ch.length; i++) for (j = i + 1; j < ch.length; j++) if (ch[i] === ch[j]) rime++;
  controlla(rime === 0, "L'infinito, versi 1-8: nessuna rima (trovate " + rime + ")");
})();

/* 11. Coerenza dei dati */
(function () {
  controlla(R.parole >= 40000 && R.parole <= 100000, "numero di parole: " + R.parole);
  controlla(dati.parole === R.parole && dati.letture === R.letture_totali, "conteggi dichiarati nei dati");
  var vietate = ["the", "love", "killer", "martin", "roma", "ok", "okay"], i;
  for (i = 0; i < vietate.length; i++) controlla(!R.letture(vietate[i])[0] || !R.letture(vietate[i])[0].noto, "parola che non deve essere nei dati: " + vietate[i]);
  var gz = require("zlib").gzipSync(require("fs").readFileSync(path.join(__dirname, "rime_dict.js")), { level: 9 }).length;
  controlla(gz < 450 * 1024, "rime_dict.js in gzip -9: " + gz + " byte (limite 460 800)");
})();

console.log(ok + " controlli superati, " + ko + " falliti");
process.exit(ko ? 1 : 0);
