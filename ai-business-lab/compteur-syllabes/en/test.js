/* Checks for the English syllable counter:  node en/test.js
   Optional full comparison with the source file:  CMUDICT=/path/to/cmudict.dict node en/test.js */
const path = require("path"), fs = require("fs"), zlib = require("zlib"), crypto = require("crypto");
const S = require("./syllables.js");
const DICT = require("./dict.js");

let ko = 0, tot = 0;
const sections = [];
function section(name, fn) { const k0 = ko, t0 = tot; fn(); sections.push(`${name}: ${tot - t0 - (ko - k0)}/${tot - t0}`); }
function check(ok, msg) { tot++; if (!ok) { ko++; console.log("KO", msg); } }
function parse(list) {            // "1: cat dog 2: water" -> [[word, count], ...]
  const out = []; let n = 0;
  for (const t of list.split(/\s+/).filter(Boolean)) { if (/^\d+:$/.test(t)) n = parseInt(t, 10); else out.push([t, n]); }
  return out;
}

/* Words with one accepted count (standard American pronunciation). */
const WORDS = parse(`
1: a I the cat dog tree strength through thought world girl queue smile while oil boil real wild child friend said
   eye eyes once one two three four five six eight nine ten twelve laugh laughed walked jumped played loved moved
   stopped asked breathe breathed clothes months rhyme hymn knight wrong cheese please prize bridge judge edge age
   are were where there here care more sure pure cure heart earth learn great break bread beat boat book moon blue
   true shoe piece field yield weird their they're we're you're I'm I'll I've I'd don't won't can't he's it's that's
   dogs cats makes times loves hopes cakes James George aisle isle quite quit squid sword tongue league vague yacht
   scratched stretched squeezed straight schooled y'all whole wolves knives lived named used closed
2: water happy mother father apple table little people purple simple bottle middle single paper never ever over
   under after open even seven about again alone away because before behind believe between city pretty money
   monkey honey baby lady quiet poet lion giant science being going doing seeing create naive naïve cafe café
   orange rhythm prism business Wednesday any many very only into also April August July Monday wanted needed
   started ended added boxes wishes faces pages roses horses judges bridges watches kisses didn't couldn't wouldn't
   shouldn't isn't wasn't doesn't haven't o'clock could've fourteen thirty forty twenty zero hundred thousand
   million sacred naked wicked hatred flower power tower shower higher player mayor layer royal loyal lawyer canyon
   beyond crying flying dying movement statement lovely likely useless hopeful homework something sometimes
   baseball someone driveway lifetime language question nation special ocean patient ancient vision region fashion
   mission picture nature future measure treasure friendly colour color centre center haiku counter squirrel
   skiing guitar unique antique fatigue dialed created? evening people's boss's mother's rhythms' gorgeous it'd settled bottled
   candle castle listen often island answer autumn column foreign knowledge psalms? shoulder building biscuit
3: beautiful banana computer elephant animal energy enemy library another tomorrow yesterday remember September
   October November December Saturday important example potato tomato umbrella hospital president wonderful
   terrible possible area idea video radio studio piano violin period serious curious various obvious previous
   museum stadium medium easier happier audience eleven seventeen seventy creative creation reaction poetry
   quietly however whatever forever together telephone alphabet recipe karate adobe sesame butterfly grandmother
   afternoon understand underneath strawberry blueberry holiday uniform universe united syllable syllables tornado
   volcano mosquito spaghetti adventure delicious musician magician direction attention completed excited invited
   expected celebrate fantastic McDonald mosaic heroic alien Italian theater theatre Alice's Saturday's
   furniture happiness yesterday's violence realize reunion coincide medicine genuine
4: everybody anybody January February television dictionary information education community activity ability
   society variety anxiety experience material apostrophe catastrophe alligator caterpillar watermelon helicopter
   calculator kindergarten intelligent impossible incredible invisible American America original political
   technology biology geography democracy emergency relationship conversation celebration graduation situation
   immediate appreciate hallelujah mysterious librarian historian reality identity curiosity? photography
5: pronunciation electricity university opportunity vocabulary imagination refrigerator congratulations
   individual international communication organization personality curiosity hippopotamus unbelievable
6: responsibility encyclopedia biodiversity
`.replace(/\b[\w']+\?/g, " "));

/* Words that are correctly said in two ways: [word, main count, all accepted counts]. */
const TWO_WAYS = [
  ["fire", 1, [1, 2]], ["hour", 1, [1, 2]], ["our", 1, [1, 2]], ["tired", 1, [1, 2]], ["desire", 2, [2, 3]],
  ["every", 3, [2, 3]], ["family", 3, [2, 3]], ["different", 3, [2, 3]], ["chocolate", 2, [2, 3]],
  ["camera", 3, [2, 3]], ["favorite", 3, [2, 3]], ["interesting", 3, [3, 4]], ["poem", 2, [1, 2]],
  ["natural", 3, [2, 3]], ["actually", 4, [3, 4]], ["comfortable", 4, [3, 4]], ["caramel", 3, [2, 3]],
  ["diamond", 2, [2, 3]], ["laboratory", 4, [4, 5]], ["jewel", 2, [1, 2]], ["prayer", 1, [1, 2]],
  ["toward", 2, [1, 2]], ["vegetable", 3, [3, 4]], ["temperature", 3, [3, 4]], ["restaurant", 3, [2, 3]],
];

/* Common words the rules alone (no dictionary) must get right. */
const RULES = parse(`
1: cat dog tree strength through thought world girl queue smile while oil boil wild child friend said one two
   three laugh laughed walked jumped played loved moved stopped asked breathe clothes months rhyme cheese bridge
   judge are were where there care more sure heart great bread boat moon blue true shoe piece field dogs makes
   times loves hopes cakes quite squid tongue league vague fire hour hire wire tired don't can't I'm we're hmm shh
2: water happy mother apple table little people purple simple bottle paper never over open seven about again
   because believe city money baby quiet poem poet lion giant science being going doing seeing create naive naïve
   cafe café orange rhythm prism business Wednesday wanted needed started boxes wishes faces pages roses horses
   judges didn't couldn't isn't o'clock hundred flower power player mayor royal lawyer canyon beyond crying flying
   movement statement lovely useless hopeful homework something sometimes baseball someone driveway language
   question nation special ocean patient ancient vision fashion picture nature colour centre squirrel chocolate
   unique settled desire entire TV zyxlor snorfle
3: beautiful banana computer elephant animal energy another tomorrow yesterday remember important example potato
   umbrella hospital wonderful terrible area idea video radio studio piano period serious curious various obvious
   museum stadium easier happier audience eleven creative creation reaction poetry however together telephone
   recipe butterfly afternoon understand strawberry holiday universe syllable adventure delicious musician
   direction excited celebrate McDonald mosaic heroic alien every family different DVD blorptastic McFlurry
4: everybody January television dictionary information education community activity society variety experience
   material alligator watermelon helicopter impossible invisible America original technology biology democracy
   conversation celebration situation appreciate mysterious
5: electricity university opportunity imagination communication organization personality
6: responsibility onomatopoeia
`);

/* Lines: 5-7-5 haiku written for this test, and well-known public-domain verse. */
const HAIKU = [
  ["Morning on the lake", "a heron lifts from the reeds", "ripples reach the shore"],
  ["Snow on the old fence", "the neighbor's cat walks slowly", "one print at a time"],
  ["Late summer evening", "crickets start their quiet song", "the porch light flickers"],
  ["Rain against the glass", "my coffee is getting cold", "I read one more page"],
  ["The last yellow leaf", "lets go of the maple branch", "and takes its sweet time"],
  ["An empty playground", "the swings are still moving, though", "somebody was here"],
  ["Under winter stars", "a train crosses the valley", "its windows all gold"],
  ["Dandelion seeds", "floating over the back fence", "nobody asked them"],
];
const LINES = [
  ["Shall I compare thee to a summer's day?", 10], 
  ["Twinkle, twinkle, little star,", 7], ["How I wonder what you are!", 7], ["Mary had a little lamb", 7],
  ["Humpty Dumpty sat on a wall", 8], ["Row, row, row your boat", 5], ["To be, or not to be, that is the question", 11],
  ["Because I could not stop for Death", 8], ["I wandered lonely as a cloud", 8], ["Tyger Tyger, burning bright", 7],
  ["Two roads diverged in a yellow wood", 9], ["Hope is the thing with feathers", 7], ["The woods are lovely, dark and deep", 8],
  ["Jack and Jill went up the hill", 7], ["Hickory, dickory, dock", 7], ["O Captain! my Captain! our fearful trip is done", 12],
  ["It was the best of times, it was the worst of times", 12], ["Roses are red, violets are blue", 9],
  // digits, apostrophes, hyphens, capitals, punctuation
  ["I have 21 cats", 6], ["21", 3], ["0", 2], ["7", 2], ["11", 3], ["100", 3], ["101", 4], ["999", 6], ["1000", 3],
  ["1,000", 3], ["12,345", 9], ["999,999", 14], ["3.5", 3], ["2nd", 2], ["3rd", 1], ["20th", 3], ["21st", 3],
  ["She's 5 and he's 17.", 7], ["Don't stop — I've got it!", 5], ["DON’T STOP", 2], ["It’s five o’clock", 4],
  ["rock-and-roll", 3], ["mother-in-law", 4], ["twenty-one well-known self-made men", 8], ["Tom & Jerry", 4],
  ["“Hello,” she said; ‘goodbye’…", 6], ["(the end)", 2], ["wait... what?!", 2], ["", 0], ["   ", 0], ["?!", 0],
  ["The dogs' bones and James's hat", 7], ["runnin' and jumpin'", 5], ["a b c", 3], ["W", 3],
];

section("words, with dictionary", () => {
  S.load(DICT);
  for (const [w, n] of WORDS) { const x = S.word(w); check(x.n === n && x.src === "dict", `${w}: expected ${n}, got ${x.n} (${x.src})`); }
});
section("words with two counts", () => {
  for (const [w, n, opts] of TWO_WAYS) { const x = S.word(w); check(x.n === n && String(x.opts) === String(opts), `${w}: expected ${n} of ${opts}, got ${x.n} of ${x.opts}`); }
  const pick = S.line("fire and family", { fire: 2, family: 2 });
  check(pick.total === 5 && pick.min === 4 && pick.max === 6, "choices: fire and family -> 5 (4 to 6), got " + JSON.stringify([pick.total, pick.min, pick.max]));
  check(S.line("fire", { fire: 7 }).total === 1, "an impossible choice is ignored");
});
section("haiku 5-7-5", () => {
  for (const h of HAIKU) { const r = S.text(h.join("\n")); check(r.lines.map(l => l.total).join("-") === "5-7-5" && r.total === 17, `${h.join(" / ")} -> ${r.lines.map(l => l.total).join("-")}`); }
});
section("lines, digits, apostrophes", () => {
  for (const [l, n] of LINES) { const r = S.line(l); check(r.total === n, `"${l}": expected ${n}, got ${r.total} [${r.words.map(w => w.word + ":" + w.n).join(" ")}]`); }
  const u = S.line("the zyxlor sleeps"); check(u.words[1].src === "est" && u.words[0].src === "dict", "unknown word is marked as estimated");
  check(S.word("21").src === "num" && S.word("21").read === "twenty one", "21 is read twenty one");
  check(S.numberWords("999999").join(" ") === "nine hundred ninety nine thousand nine hundred ninety nine", "999999 in words");
  const t = S.text("one\n\ntwo words"); check(t.lines.length === 3 && t.total === 3 && t.words === 3, "text: lines, total and words");
});
section("dictionary file", () => {
  // 1. every word of the dictionary gives its count back, and the whole table matches the digest written by make_dict.py
  const words = []; S.unpack(DICT.same, w => words.push(w));
  for (const k in DICT.diff) S.unpack(DICT.diff[k], w => words.push(w));
  words.sort();
  check(words.length === DICT.words && S.size === DICT.words, `word count: ${words.length} / ${DICT.words}`);
  let notDict = 0; const rows = [];
  for (const w of words) { const x = S.word(w); if (x.src !== "dict" || x.key !== w) notDict++; rows.push(w + " " + (x.opts && x.opts.indexOf(x.n) === -1 ? "?" : x.n)); }
  check(notDict === 0, `${notDict} dictionary words are not found by lookup`);
  const digest = crypto.createHash("sha256").update(rows.join("\n")).digest("hex");
  check(digest === DICT.digest, "reconstruction: the counts given by engine + dict.js do not match the table built from CMUdict (run make_dict.py again)");
  // 2. size
  const gz = zlib.gzipSync(fs.readFileSync(path.join(__dirname, "dict.js")), { level: 9 }).length;
  check(gz < 450000, `dict.js gzip size ${gz} >= 450000`);
  // 3. optional: compare with the raw CMUdict file (first pronunciation), listing the documented adjustments
  if (process.env.CMUDICT) {
    const first = new Map();
    for (let l of fs.readFileSync(process.env.CMUDICT, "utf8").split("\n")) {
      l = l.split(" #")[0].trim(); if (!l) continue;
      const p = l.split(/\s+/), w = p[0].replace(/\(\d+\)$/, "");
      if (!first.has(w)) first.set(w, Math.max(1, p.slice(1).filter(x => /[012]$/.test(x)).length));
    }
    let same = 0, adjusted = 0, missing = 0;
    for (const [w, n] of first) { if (!/^[a-z'\-]+$/.test(w)) continue; const x = S.word(w); if (x.src !== "dict") missing++; else if (x.n === n) same++; else if (x.opts && x.opts.indexOf(n) !== -1) adjusted++; else missing++; }
    check(missing === 0, `${missing} CMUdict words are not given back`);
    console.log(`   raw CMUdict: ${same} words identical to the first pronunciation, ${adjusted} adjusted (fire, hour…: CMUdict count kept as second count)`);
  }
});
section("rules alone (no dictionary)", () => {
  // a fresh copy of the engine, without dict.js
  delete require.cache[require.resolve("./syllables.js")];
  const R = require("./syllables.js");
  for (const [w, n] of RULES) { const x = R.word(w); check(x.n === n && x.src === "est" && !x.opts, `${w}: expected ${n}, got ${x.n} (${x.src})`); }
  for (const h of HAIKU.slice(0, 4)) check(R.text(h.join("\n")).lines.map(l => l.total).join("-") === "5-7-5", "rules: " + h.join(" / "));
  check(R.ready === false && R.line("I have 21 cats").total === 6, "numbers work without the dictionary");
});

sections.forEach(s => console.log(s));
console.log(`${tot - ko}/${tot} passed`);
process.exit(ko ? 1 : 0);
