#!/usr/bin/env python3
"""Build en/dict.js (syllable counts for the English tools) from CMUdict.

    python3 en/make_dict.py                 # downloads CMUdict (pinned commit) into a temporary folder
    python3 en/make_dict.py path/to/cmudict.dict
    python3 en/make_dict.py --ref ref.json  # also dump the reference table {word: [count, other counts...]}

What it does
  1. Reads CMUdict. Syllables of a pronunciation = number of vowel phonemes (the ones with a stress digit 0/1/2).
  2. Reference count of a word = count of its FIRST pronunciation; the other pronunciations give the
     alternative counts ("fire: 1 or 2"). Two documented adjustments, see normalise() and EXTRA_ALT.
  3. Asks the rules engine (syllables.js, through node) for its own estimate of every word and stores
     only what is needed: the list of known words, and the count of those the rules get wrong.
  4. Checks that the engine + dict.js give back the reference count for 100 % of the words.

Run it again after ANY change to the rules in syllables.js, then run `node en/test.js`.
"""
import sys, os, re, json, gzip, hashlib, subprocess, tempfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
COMMIT = "74790861f652b15e4ac49015a90074ad62a27690"
URL = "https://raw.githubusercontent.com/cmusphinx/cmudict/" + COMMIT + "/cmudict.dict"

# Second counts that CMUdict does not list but that standard dictionaries do (kept as alternatives only).
EXTRA_ALT = {"chocolate": [3], "comfortable": [3], "vegetable": [4], "laboratory": [5], "caramel": [2],
             "diamond": [3], "poem": [1], "poems": [1]}


# Second pronunciations of CMUdict that are a different word or an oddity (fine = "fee-nay"): not shown.
NO_ALT = {"fine", "spring", "springs", "located", "cache", "charles", "miles", "current", "trying"}
# First pronunciation of CMUdict is the clipped one; dictionaries give the fuller count first.
MAIN = {"platinum": 3}


def skeleton(pron):
    """Consonants of a pronunciation, roughly: two pronunciations of the same word that only differ by a
    dropped or added vowel (fam-i-ly / fam-ly) share it; a spelled-out abbreviation (us / U.S.) does not."""
    out = []
    for p in pron:
        if p[-1] in "012":
            if p[:-1] != "ER":
                continue
            p = "R"
        if p in ("Y", "W", "HH"):
            continue
        p = {"CH": "SH", "JH": "ZH", "T": "D"}.get(p, p)
        if not out or out[-1] != p:
            out.append(p)
    return out


def normalise(word, prons):
    """Returns (main count, [other counts]).

    Main count = first pronunciation of CMUdict, with one adjustment. CMUdict writes fire, hour, desire,
    tired... with a separate "ER" vowel (F AY1 ER0 = 2 syllables), but not consistently (admire and vampire
    have one syllable less). Dictionaries count these words without that extra syllable (fire 1, hour 1,
    desire 2). For the spellings -ire/-yre/-ir+suffix and -our we therefore take the shorter count as the
    main one and keep CMUdict's count as the alternative.

    Other counts = the other pronunciations of CMUdict, when they are the same word said with one syllable
    more or less (see skeleton); spelled-out abbreviations and words of 3 letters or fewer are ignored."""
    first = prons[0]
    counts = [max(1, sum(1 for p in pr if p[-1] in "012")) for pr in prons]
    raw = counts[0]
    joined = " ".join(first)
    smooth = 0
    if re.search(r"[iy]r", word) and not re.search(r"iron|[ae]ir|ier|yer|irr", word):
        smooth += len(re.findall(r"AY\d ER0", joined))
    if "our" in word:
        smooth += len(re.findall(r"AW\d ER0", joined))
    main = max(raw - smooth, 1)
    alts = set()
    if main != raw:
        alts.add(raw)
    if len(word) > 3 and word not in NO_ALT:
        sk = skeleton(first)
        for pr, c in zip(prons[1:], counts[1:]):
            if abs(c - raw) == 1 and skeleton(pr) == sk:
                alts.add(c)
    alts |= set(EXTRA_ALT.get(word, []))
    if word in MAIN:
        alts.add(main); main = MAIN[word]
    alts.discard(main)
    return main, sorted(alts)


def read_cmudict(path):
    prons, skipped = {}, 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.split(" #")[0].strip()
            if not line:
                continue
            parts = line.split()
            word = parts[0]
            if word.endswith(")") and "(" in word:
                word = word[:word.rindex("(")]
            prons.setdefault(word, []).append(parts[1:])
    ref = {}
    for word, pr in prons.items():
        # the tools never look up words with dots or digits ("a.m.", "cnn.com"): leave them out
        if not all(c in "abcdefghijklmnopqrstuvwxyz'-" for c in word):
            skipped += 1
            continue
        ref[word] = normalise(word, pr)
    return ref, skipped, len(prons)


def rule_counts(words):
    js = ("const S=require(%s);let d='';process.stdin.on('data',c=>d+=c).on('end',()=>{"
          "process.stdout.write(JSON.stringify(JSON.parse(d).map(w=>S.wordRules(w))))})") % json.dumps(os.path.join(HERE, "syllables.js"))
    out = subprocess.run(["node", "-e", js], input=json.dumps(words), capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def pack(words):
    """Front coding: <number of letters shared with the previous word, 0-9><the rest>."""
    out, prev = [], ""
    for w in sorted(words):
        k = 0
        while k < 9 and k < len(prev) and k < len(w) and prev[k] == w[k]:
            k += 1
        out.append(str(k) + w[k:])
        prev = w
    return "".join(out)


def main():
    args = sys.argv[1:]
    ref_out = None
    if "--ref" in args:
        i = args.index("--ref"); ref_out = args[i + 1]; del args[i:i + 2]
    if args:
        src = args[0]
    else:
        src = os.path.join(tempfile.gettempdir(), "cmudict-" + COMMIT[:12] + ".dict")
        if not os.path.exists(src):
            print("downloading", URL)
            urllib.request.urlretrieve(URL, src)
    ref, skipped, total = read_cmudict(src)
    words = sorted(ref)
    rules = rule_counts(words)
    if ref_out:
        json.dump({w: [ref[w][0]] + ref[w][1] for w in words}, open(ref_out, "w"))

    same = [w for w, r in zip(words, rules) if r == ref[w][0]]
    diff = {}
    for w, r in zip(words, rules):
        if r != ref[w][0]:
            diff.setdefault(str(ref[w][0]), []).append(w)
    alt = {}
    for w in words:
        if ref[w][1]:
            alt.setdefault(",".join(map(str, ref[w][1])), []).append(w)
    digest = hashlib.sha256("\n".join("%s %d" % (w, ref[w][0]) for w in words).encode()).hexdigest()
    data = {"version": 1, "source": "CMUdict " + COMMIT[:12], "words": len(words), "digest": digest,
            "same": pack(same), "diff": {k: pack(v) for k, v in sorted(diff.items(), key=lambda x: int(x[0]))},
            "alt": {k: " ".join(v) for k, v in sorted(alt.items())}}
    js = ("/* Syllable counts derived from the CMU Pronouncing Dictionary (CMUdict).\n"
          "   Copyright (C) 1993-2015 Carnegie Mellon University. All rights reserved.\n"
          "   Redistributed under its BSD-style licence: see LICENCE-CMUDICT.txt. Generated by make_dict.py: do not edit. */\n"
          "(function(r){var d=" + json.dumps(data, separators=(",", ":"), ensure_ascii=True) +
          ";if(typeof module!==\"undefined\"&&module.exports)module.exports=d;"
          "else if(r.Syllables&&r.Syllables.load)r.Syllables.load(d);else r.SyllablesDict=d;"
          "})(typeof window!==\"undefined\"?window:this);\n")
    dest = os.path.join(HERE, "dict.js")
    with open(dest, "w", encoding="utf-8") as f:
        f.write(js)

    # full check: engine + dict.js must give the reference count and alternatives for every word
    check = ("const S=require(%s);S.load(require(%s));let d='';process.stdin.on('data',c=>d+=c).on('end',()=>{"
             "const ref=JSON.parse(d);let bad=[];for(const w in ref){const x=S.word(w);const o=(x.opts||[x.n]).filter(v=>v!==x.n);"
             "if(x.src!=='dict'||x.n!==ref[w][0]||o.join()!==ref[w].slice(1).join())bad.push(w)}"
             "process.stdout.write(JSON.stringify(bad))})") % (json.dumps(os.path.join(HERE, "syllables.js")), json.dumps(dest))
    bad = json.loads(subprocess.run(["node", "-e", check], input=json.dumps({w: [ref[w][0]] + ref[w][1] for w in words}),
                                    capture_output=True, text=True, check=True).stdout)
    raw = len(js.encode())
    gz = len(gzip.compress(js.encode(), 9))
    print("CMUdict entries: %d words (%d left out: dots or digits)" % (total, skipped))
    print("words in dict.js: %d (%d with a second count)" % (len(words), sum(1 for w in words if ref[w][1])))
    print("rules alone agree with the reference: %d / %d = %.2f %%" % (len(same), len(words), 100 * len(same) / len(words)))
    print("dict.js: %d bytes raw, %d bytes gzip -9 (python gzip level 9)" % (raw, gz))
    print("reconstruction check: %d / %d words exact" % (len(words) - len(bad), len(words)))
    if bad:
        print("MISMATCH:", bad[:30]); sys.exit(1)


if __name__ == "__main__":
    main()
