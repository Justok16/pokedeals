/* English syllable counter — engine (no dependencies).
   Counts come from a dictionary built from CMUdict (dict.js, loaded on demand) and,
   for words the dictionary does not know, from the spelling rules below.
   IMPORTANT: dict.js only stores the words whose dictionary count differs from estimate().
   After any change to the rules, run `python3 en/make_dict.py` again, then `node en/test.js`. */
(function (root) {
  "use strict";

  /* ---------- 1. Rules: estimate the count from the spelling ---------- */

  // The most common words that the rules below get wrong (keeps the tool sensible before the dictionary arrives).
  // Format: count, then the words that have this count.
  var EXC = {};
  ("1 bye ciao ct dr fs gmbh hz isle juan lb lbs ln mc ms mt prayer prayers sao st 2 ac acne ap ascii aug av ave " +
   "ba baseball baseline belgium berkeley bracelet bracelets business cafe canyon cashiers catholic cds ce " +
   "charleston chelsea chile chocolate cnet cooper desperate diamond diamonds elsewhere emerald eos eu evening " +
   "fashion filename firefox fireplace firewall flickr forecast forecasts frederick frontier genius genre genres " +
   "geo georgia giant giants guinea hereby homepage household households housewares housewives hyundai ids " +
   "interest interests ip jesse joel jose julia kenya leonard lifestyle lifetime likewise livestock louis louise " +
   "luis maui maybe monte mpeg mrs myanmar naked nike ok opera pcs pierre pipeline platinum porsche premier " +
   "princeton privilege safety samuel sanyo science scotia scsi several shakespeare soldier soldiers somehow " +
   "someone something sometimes somewhat somewhere statewide theorem theories theory thereby therefore thereof " +
   "timeline trademark trademarks tvs ui uk ul uv verde wednesday whereas wholesale wicked widespread wm " +
   "worcester xbox 3 aaa abc abs acc acm adobe alien alliance ambien amd angeles anime aol apache api ati atm " +
   "australia beautifully behaviour beverages blvd boolean businesses ceo cgi cia cio conferencing convenience " +
   "convenient cpu cycling decorative diego differently dna dui dvds ecuador elliott epa especially everyday " +
   "everyone everything everywhere familiar fbi fda gabriel gambling garcia genuine hawaiian hiv ibm influenced " +
   "infrared interested interesting irs israel julian korean likelihood linear louisville mba mercedes mit " +
   "montgomery montreal moreover museums nba niagara nuclear oasis orleans overseas parliament pavilion " +
   "privileges rca realize realized realtor realtors realty recipe recipes recovery rna rwanda samoa sciences " +
   "scientist scientists seattle shareholders sierra solely somebody stakeholders suicide temperature " +
   "temperatures theater theaters theatre tuition url urls usa usb valuable vegetable vegetables vienna vietnam " +
   "vip virginia watershed wyoming zimbabwe 4 adsl albuquerque aluminium appreciate associate associates " +
   "behavioral california caribbean coalition diabetes dietary edinburgh elementary enabling espn etc european " +
   "everybody geographic geography geology geometry hierarchy ieee influences isbn karaoke laboratories " +
   "laboratory marijuana nevertheless nvidia oecd oriental oriented pennsylvania physically realistic reality " +
   "recycling satisfactory scientific societies usda varieties veterinary vietnamese 5 appreciated appreciation " +
   "associated association associations christianity experiencing genealogy geographical geological initiated " +
   "louisiana memorabilia minneapolis negotiation negotiations orientation parliamentary proprietary 6 " +
   "mediterranean periodically 7 confidentiality ")
    .split(" ").forEach((function () {
      var n = 0;
      return function (t) { if (/^\d$/.test(t)) n = +t; else if (t) EXC[t] = n; };
    })());

  var LETTER_NAMES = { w: 3 };   // every other letter name has one syllable

  function estimate(word) {
    var w = String(word).toLowerCase().replace(/[^a-z]/g, "");
    if (!w) return 0;
    if (EXC.hasOwnProperty(w)) return EXC[w];
    if (w.length === 1) return LETTER_NAMES[w] || 1;
    if (!/[aeiouy]/.test(w)) {                                // no vowel letter: a sound (hmm, shh) or initials (TV, DVD)
      if (w.length > 5 || /^(?:h+m+|m+|s+h+|ps+t|b+r+|g+r+|z+|tsk|pf+t|ng|nth|[^aeiouy])$/.test(w) || /(.)\1\1/.test(w)) return 1;
      for (var q = 0, t = 0; q < w.length; q++) t += LETTER_NAMES[w[q]] || 1;
      return t;
    }
    var extra = 0, s = w;

    if (/^mc/.test(s)) { extra++; s = s.slice(2); }           // McDonald = Mac-Don-ald
    s = s.replace(/qu/g, "q");                                // "qu" is one consonant sound (quiet, queue, unique)
    // y: consonant at the start of a word and between vowels (yes, player, beyond, lawyer)
    s = s.replace(/^y(?=[aeiou])/, "j").replace(/([aeiouw])y(?=[aeiou])/g, "$1j");
    s = s.replace(/y(?=(?:ard|ards)$)/, "j");                 // barnyard, vineyard
    // y after a consonant and before a vowel is its own syllable (cry-ing, hy-ena, my-opic)
    s = s.replace(/([^aeiouy])y(?=[aeiou])/g, "$1y.");

    var groups = s.match(/[aeiouy]+/g), n = groups ? groups.length : 0;
    if (!n) return 1 + extra;

    /* --- silent letters --- */
    if (n > 1) {
      // final silent e (make, time) — but not -le / -re after a consonant (table, acre)
      if (/[^aeiouy.]e$/.test(s) && !/[^aeiouylr.]le$/.test(s) && !/[bcdgkptf]re$/.test(s)) n--;
      // -es: silent unless it follows a hissing sound (boxes, wishes, faces, pages) or -Cle/-Cre (tables, acres)
      else if (/[^aeiouy.]es$/.test(s) && !/(?:[sxzcg]|ch|sh)es$/.test(s) && !/[^aeiouylr.]les$/.test(s) && !/[bcdgkptf]res$/.test(s)) n--;
      // -ed: silent unless it follows t or d (wanted, needed) or -Cle/-Cre + d (settled, hundred)
      else if (/[^aeiouy.]ed$/.test(s) && !/[td]ed$/.test(s) && !/[^aeiouylr.]led$/.test(s) && !/[bcdgkptf]red$/.test(s)) n--;
    }
    // silent e kept before a suffix: lovely, useless, hopeful, movement, likeness
    if (/[^aeiouy.]e(?:ly|less|lessly|lessness|ful|fully|fulness|ness|nesses)$/.test(s) && n > 2) n--;
    else if (/[^aeiouylmn.]ements?$/.test(s) && n > 2) n--;
    // silent e inside a compound: homework, fireman, lakeside, Cleveland
    if (n > 2 && /[aeiouy][^aeiouy.]{1,2}e(?:man|men|mann|sman|smen|way|ways|land|house|houses|ville|sville|wood|woods|stone|stones|head|heads|back|backs|like|lines|work|works|book|books|ware|more|town|side|some|well|berg|hart|field|fields)$/.test(s)) n--;

    /* --- two vowel letters, two syllables --- */
    var m = function (re) { var r = s.match(re); return r ? r.length : 0; };
    extra += m(/sms?$/);                                       // prism, sarcasm, -ism
    extra += m(/thms?$/);                                      // rhythm, algorithm
    extra += m(/i[ao](?!u)/g) - m(/(?:[cstgx]|ss)i(?:a[ln]|on)/g) - m(/nion|lli[ao]|lians?$|[sc]ia$|[nv]iors?$|rriage/g) - m(/[cstx]ia(?:te|t[io])/g); // radio, media, lion — not nation, special
    extra += m(/iu(?=[ms])/g);                                 // stadium, radius
    extra += m(/[^cstgx]iou/g);                                // serious, curious — not delicious
    extra += m(/[aeiouy][^aeiouy.]+ie(?:r|rs|st)$/) + m(/[^aeiou]ie(?:t|ts|ty|nce|nces|nced|nt|nts)$/) - m(/(?:[ct]|ss|nsc)ien(?:ce|ces|ced|t|ts)$/g); // easier, quiet, client — not patient
    extra += m(/[^gc]eo(?!u)/g) + m(/[^gct]eou/g) - m(/^(?:people|leopard|jeopard|yeom)/); // video, theory — not pigeon, gorgeous
    extra += m(/[aeiouy].*[^aeiou.]eas?$/);                    // idea, area
    extra += m(/^(?:re|pre)(?:a[cdfglmnprstv]|e[lnsvx]|i[nmg]|u[nst])/) - m(/^(?:real|read|reap|rear|reas|reach|preach|reef|reel|reed|reek|preen|rein$|reins|reign|reind|rous|reuben|reuter)/); // react, reenter, reunite
    extra += m(/crea(?=t)/g) - m(/creature/g);                // create, creation
    extra += m(/[^qg]ua(?!y)/g) + m(/^ua/);                    // actual, usual, graduate — not quality, guard
    extra += m(/[^qg]ue(?:l|ls|t|ts|nt|nce|ncy)\b/g); // cruel, duet, fluent
    extra += m(/[^qg]ui(?:ng|ty|tous|sh|d|ds|n|ns)$/g);        // doing-like: arguing, annuity, fluid, ruin
    extra += m(/[^qg]uo/g) + m(/uou/g) - m(/[^qg]uou/g);       // duo, virtuoso, continuous
    extra += m(/ao(?!u)/g);                                    // chaos, cacao
    extra += m(/a(?:ic|ics|ism)$/) + m(/^naive/);               // mosaic, naive
    extra += m(/[oe]ing/g) + m(/o(?:ic|ics|ical|ism)$/);            // going, seeing, heroic
    extra += m(/oe(?:[mt]|try|tic)/g) + m(/[^aeiou]oer/g);     // poem, poet, doer
    extra += m(/^coo(?:p|rd)/) + m(/^zoo(?=l)/) - m(/^coop(?:s|ed)?$/); // cooperate, zoology
    extra += m(/eu[ms]$/);                                     // museum, nucleus
    extra += m(/ii/g);                                         // skiing
    extra -= m(/[aeiou]gues?$/) + m(/ngues?$/) + m(/ically$/);        // league, tongue (argue keeps its -gue), basically

    n += extra;
    return n < 1 ? 1 : n;
  }

  /* ---------- 2. Numbers written in digits ---------- */

  var ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
    "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"];
  var TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"];
  var SCALES = ["", "thousand", "million", "billion", "trillion"];
  var NUM = { zero: 2, one: 1, two: 1, three: 1, four: 1, five: 1, six: 1, seven: 2, eight: 1, nine: 1, ten: 1, eleven: 3,
    twelve: 1, thirteen: 2, fourteen: 2, fifteen: 2, sixteen: 2, seventeen: 3, eighteen: 2, nineteen: 2, twenty: 2,
    thirty: 2, forty: 2, fifty: 2, sixty: 2, seventy: 3, eighty: 2, ninety: 2, hundred: 2, thousand: 2, million: 2,
    billion: 2, trillion: 2, point: 1, and: 1, percent: 2,
    first: 1, second: 2, third: 1, fourth: 1, fifth: 1, sixth: 1, seventh: 2, eighth: 1, ninth: 1, tenth: 1, eleventh: 3,
    twelfth: 1, thirteenth: 2, fourteenth: 2, fifteenth: 2, sixteenth: 2, seventeenth: 3, eighteenth: 2, nineteenth: 2,
    twentieth: 3, thirtieth: 3, fortieth: 3, fiftieth: 3, sixtieth: 3, seventieth: 4, eightieth: 3, ninetieth: 3,
    hundredth: 2, thousandth: 2, millionth: 2, billionth: 2, trillionth: 2, zeroth: 2 };
  var ORD = { one: "first", two: "second", three: "third", five: "fifth", eight: "eighth", nine: "ninth", twelve: "twelfth" };

  function under1000(n, out) {
    if (n >= 100) { out.push(ONES[Math.floor(n / 100)], "hundred"); n %= 100; }
    if (n >= 20) { out.push(TENS[Math.floor(n / 10)]); n %= 10; if (n) out.push(ONES[n]); }
    else if (n > 0) out.push(ONES[n]);
  }
  // "21" -> ["twenty","one"] ; "3.5" -> three point five ; "007" -> zero zero seven ; "2nd" -> second
  function numberWords(str) {
    var t = String(str).toLowerCase(), ord = /(?:st|nd|rd|th)$/.test(t);
    t = t.replace(/(?:st|nd|rd|th)$/, "").replace(/,/g, "");
    var parts = t.split("."), ip = parts[0], out = [], i;
    if (!/^\d+$/.test(ip)) return [];
    if ((ip.length > 1 && ip[0] === "0") || ip.length > 15) {
      for (i = 0; i < ip.length; i++) out.push(ONES[+ip[i]]);
    } else if (/^0+$/.test(ip)) out.push("zero");
    else {
      var chunks = [], x = ip;
      while (x.length) { chunks.unshift(+x.slice(-3)); x = x.slice(0, -3); }
      for (i = 0; i < chunks.length; i++) {
        if (!chunks[i]) continue;
        under1000(chunks[i], out);
        var sc = SCALES[chunks.length - 1 - i]; if (sc) out.push(sc);
      }
    }
    if (parts.length > 1 && /^\d+$/.test(parts[1])) {
      out.push("point");
      for (i = 0; i < parts[1].length; i++) out.push(ONES[+parts[1][i]]);
    } else if (ord && out.length) {
      var last = out[out.length - 1];
      out[out.length - 1] = ORD[last] || (/y$/.test(last) ? last.slice(0, -1) + "ieth" : last + "th");
    }
    return out;
  }
  function numberCount(words) { var n = 0, i; for (i = 0; i < words.length; i++) n += NUM[words[i]] || estimate(words[i]); return n; }

  /* ---------- 3. Dictionary (optional, loaded after the page) ---------- */

  var DICT = null, ALT = null, size = 0;

  // Front-coded word list: each word is written as <digit = letters shared with the previous word><rest>.
  function unpack(str, fn) {
    var re = /(\d)([^\d]*)/g, prev = "", r;
    while ((r = re.exec(str))) { prev = prev.slice(0, +r[1]) + r[2]; fn(prev); }
  }
  /* data = { same: packed words whose count equals estimate(word),
              diff: { "<count>": packed words whose count differs from estimate(word) },
              alt:  { "<other counts, comma separated>": "word word …" }  (second pronunciations) } */
  function load(data) {
    var d = new Map(), a = new Map(), k;
    unpack(data.same, function (w) { d.set(w, 0); });
    for (k in data.diff) if (data.diff.hasOwnProperty(k)) (function (n) { unpack(data.diff[k], function (w) { d.set(w, n); }); })(+k);
    for (k in data.alt) if (data.alt.hasOwnProperty(k)) (function (list) {
      data.alt[k].split(" ").forEach(function (w) { if (w) a.set(w, list); });
    })(k.split(",").map(Number));
    DICT = d; ALT = a; size = d.size; api.ready = true; api.size = size;
    return size;
  }
  function inDict(w) { return DICT !== null && DICT.has(w); }
  function dictCount(w) { var n = DICT.get(w); if (n === 0) { n = wordRules(w); } return n < 1 ? 1 : n; }

  /* ---------- 4. One word ---------- */

  function normalize(tok) {
    var w = String(tok).toLowerCase().replace(/[\u2018\u2019\u02bc`\u00b4]/g, "'").replace(/[\u2010\u2011]/g, "-");
    w = w.replace(/\u00e6/g, "ae").replace(/\u0153/g, "oe").replace(/\u00df/g, "ss").replace(/\u00f8/g, "o");
    if (w.normalize) w = w.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    return w.replace(/[^a-z0-9'.,\-]/g, "");
  }

  var SIBILANT = /(?:[sxz]|ch|sh|[cgsz]e|dge)$/;
  // Rules for one written word that may hold apostrophes (don't, it'll, James's) — no dictionary involved.
  function wordRules(w) {
    var r = resolve(w, true);
    return r.n;
  }

  // Returns {n, opts (sorted list of possible counts) or null, src: "dict" | "est"}
  function resolve(w, rulesOnly) {
    var has = function (x) { return !rulesOnly && inDict(x); };
    var hit = function (x) {
      var n = dictCount(x), alts = ALT.get(x), opts = null;
      if (alts) { opts = alts.concat([n]).sort(function (p, q) { return p - q; }); }
      return { n: n, opts: opts, src: "dict" };
    };
    var shift = function (r, k) {
      return { n: r.n + k, opts: r.opts ? r.opts.map(function (v) { return v + k; }) : null, src: r.src };
    };
    if (has(w)) return hit(w);
    var core = w.replace(/^['\-]+|['\-]+$/g, "");
    if (core !== w) { if (!core) return { n: 0, opts: null, src: "est" }; if (has(core)) return hit(core); w = core; }

    var i, base, r;
    if (w.indexOf("-") !== -1) {                               // well-known, twenty-one: add the parts
      var parts = w.split("-"), tot = { n: 0, opts: [0], src: "dict" };
      for (i = 0; i < parts.length; i++) {
        if (!parts[i]) continue;
        r = resolve(parts[i], rulesOnly);
        var o = r.opts || [r.n], nw = [], a, b;
        for (a = 0; a < tot.opts.length; a++) for (b = 0; b < o.length; b++) if (nw.indexOf(tot.opts[a] + o[b]) === -1) nw.push(tot.opts[a] + o[b]);
        tot.opts = nw.sort(function (p, q) { return p - q; }); tot.n += r.n;
        if (r.src !== "dict") tot.src = "est";
      }
      if (tot.opts.length < 2) tot.opts = null;
      if (tot.n < 1) tot.n = 1;
      return tot;
    }
    var ap = w.lastIndexOf("'");
    if (ap > 0) {
      base = w.slice(0, ap); var suf = w.slice(ap + 1), endsC = /[^aeiouy']$/.test(base), k = null;
      if (suf === "s" || suf === "") k = SIBILANT.test(base) && suf === "s" ? 1 : 0;       // boss's, dogs'
      else if (suf === "t" && /n$/.test(base)) {                                           // didn't (2) / don't (1)
        base = base.slice(0, -1); k = /^(?:ca|wo|do|ai|sha|are|were|may)$/.test(base) ? 0 : 1;
      }
      else if (suf === "ll" || suf === "ve") k = endsC ? 1 : 0;                           // it'll, could've / I'll, I've
      else if (suf === "d") k = /[td]$/.test(base) ? 1 : 0;                               // it'd / I'd
      else if (suf === "re" || suf === "m" || suf === "em") k = suf === "em" ? 1 : 0;
      if (k !== null) { r = resolve(base, rulesOnly); return shift(r, k); }
      // o'clock, d'Artagnan, rock'n'roll: read the pieces together
      var joined = w.replace(/'/g, "");
      if (has(joined)) return hit(joined);
      var segs = w.split("'"), sum = 0;
      for (i = 0; i < segs.length; i++) if (segs[i]) sum += (segs[i].length === 1 && /[^aeiouy]/.test(segs[i]) && i < segs.length - 1) ? 0 : estimate(segs[i]);
      return { n: sum < 1 ? 1 : sum, opts: null, src: "est" };
    }
    if (!rulesOnly && DICT) {
      if (/in$/.test(w) && has(w + "g")) return hit(w + "g");   // runnin' -> running
    }
    return { n: estimate(w), opts: null, src: "est" };
  }

  // Public: analyse one token as typed. choices = {word: preferred count} for words with two readings.
  function word(tok, choices) {
    var raw = String(tok), w = normalize(raw), out;
    if (/^[&%]$/.test(raw)) { var nm = raw === "&" ? "and" : "percent"; return { word: raw, key: nm, n: NUM[nm], opts: null, src: "num", read: nm }; }
    if (/^\d/.test(w)) {
      var words = numberWords(w);
      return { word: raw, key: w, n: numberCount(words), opts: null, src: "num", read: words.join(" ") };
    }
    w = w.replace(/[.,\d]/g, "");
    if (!/[a-z]/.test(w)) return { word: raw, key: w, n: 0, opts: null, src: "est" };
    var letters = w.replace(/[^a-z]/g, "");
    if (DICT) out = resolve(w, false);
    else { out = resolve(w, true); out.src = "est"; out.opts = null; }
    var res = { word: raw, key: w, n: out.n, opts: out.opts, src: out.src };
    if (res.opts && choices && choices.hasOwnProperty(w) && res.opts.indexOf(choices[w]) !== -1) res.n = choices[w];
    return res;
  }

  /* ---------- 5. Lines and texts ---------- */

  var L = "A-Za-z\\u00c0-\\u00d6\\u00d8-\\u00f6\\u00f8-\\u024f";
  var TOKEN = new RegExp("\\d+(?:,\\d{3})*(?:\\.\\d+)?(?:st|nd|rd|th)?(?![" + L + "])|\\d+|['\\u2019]?[" + L + "]+(?:['\\u2019\\u2010\\u2011-][" + L + "]+)*['\\u2019]?|[&%]", "g");

  function tokens(str) { return String(str).match(TOKEN) || []; }

  function line(str, choices) {
    var ts = tokens(str), ws = [], total = 0, min = 0, max = 0, i;
    for (i = 0; i < ts.length; i++) {
      var x = word(ts[i], choices);
      if (!x.n) continue;
      // typographic quotes around a word are not part of it
      x.word = x.word.replace(/^['\u2019]+/, "").replace(/['\u2019]+$/, function (q) { return /s$/i.test(x.word.slice(0, -q.length)) || /in$/i.test(x.word.slice(0, -q.length)) ? "\u2019" : ""; });
      ws.push(x); total += x.n;
      min += x.opts ? x.opts[0] : x.n; max += x.opts ? x.opts[x.opts.length - 1] : x.n;
    }
    return { words: ws, total: total, min: min, max: max };
  }

  function text(str, choices) {
    var ls = String(str).split(/\r?\n/), out = [], total = 0, nw = 0, min = 0, max = 0, i;
    for (i = 0; i < ls.length; i++) {
      var r = line(ls[i], choices); out.push(r);
      total += r.total; nw += r.words.length; min += r.min; max += r.max;
    }
    return { lines: out, total: total, words: nw, min: min, max: max };
  }

  function count(str) { return text(str).total; }

  var api = { count: count, word: word, line: line, text: text, estimate: estimate, wordRules: wordRules,
    numberWords: numberWords, load: load, unpack: unpack, ready: false, size: 0 };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else {
    root.Syllables = api;
    if (root.SyllablesDict) load(root.SyllablesDict);
  }
})(typeof window !== "undefined" ? window : this);
