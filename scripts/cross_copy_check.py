import re,sys,docx
seen={}
for p in sys.argv[1:]:
    paste=[x.text for x in docx.Document(p).paragraphs if x.runs and x.runs[0].font.name=='Consolas']
    for s in {y.strip() for t in paste for y in re.split(r'(?<=[.!?])\s+',t) if len(y.split())>=5}:
        if not re.search(r'Independent retelling|Not affiliated|AI-generated audio',s): seen.setdefault(s,[]).append(p)
dup={s:ps for s,ps in seen.items() if len(ps)>1}
print("shared ready-to-paste sentences:",len(dup))
for s,ps in dup.items(): print(" -",s[:90],"->",", ".join(ps))
