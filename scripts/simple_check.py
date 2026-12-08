"""Plain-English and ElevenLabs script check.
python simple_check.py script.txt [--plain clean.txt]
Counts spoken words (audio tags removed, cap 110), lists sentences over 14 words, 4+ syllable words,
digits not yet spelled out, ALL-CAPS emphasis words (aim for 1-2) and the audio tags used.
--plain writes a copy without tags, ellipses or caps emphasis, for any other text-to-speech tool."""
import re, sys
raw = open(sys.argv[1], encoding='utf-8').read()
tags = re.findall(r'\[([^\]]*)\]', raw)
t = re.sub(r'\[[^\]]*\]|<[^>]*>', '', raw)  # drop audio tags and breaks
sents = [x.strip() for x in re.split(r'(?<=[.!?])\s+|\n+', t) if re.search(r'[A-Za-z]', x)]
def syl(w):
    w = w.lower(); n = len(re.findall(r'[aeiouy]+', w))
    return max(n - (1 if w.endswith('e') and n > 1 else 0), 1)
words = re.findall(r"[A-Za-z0-9'₹]+", t)
caps = [w for w in re.findall(r"\b[A-Z][A-Z']+\b", t) if len(w) > 1]
print(f"spoken words: {len(words)} {'OK' if len(words) <= 110 else 'OVER the 110 cap'}")
print(f"average {len(words) / max(len(sents), 1):.1f} words a sentence")
print("over 14 words:", *[x for x in sents if len(x.split()) > 14], sep="\n  ")
print("4+ syllables:", ", ".join(sorted({w for w in re.findall(r"[A-Za-z']+", t) if syl(w) >= 4})))
print("digits to spell out:", ", ".join(re.findall(r"[₹$]?\d[\d,.%]*", t)) or "none")
print(f"ALL-CAPS words ({len(caps)}, aim for 1-2):", ", ".join(caps) or "none")
print(f"audio tags ({len(tags)}):", ", ".join(tags) or "none")
if '--plain' in sys.argv:
    p = re.sub(r'\.\.\.|…', ',', t)
    p = re.sub(r"\b[A-Z][A-Z']+\b", lambda m: m.group(0).capitalize() if len(m.group(0)) > 3 else m.group(0), p)
    p = re.sub(r'[ \t]+', ' ', re.sub(r' ,', ',', p))
    p = '\n'.join(l.strip() for l in p.splitlines() if l.strip()) + '\n'
    out = sys.argv[sys.argv.index('--plain') + 1]
    open(out, 'w', encoding='utf-8').write(p)
    print('wrote', out)
