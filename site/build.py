#!/usr/bin/env python3
"""Build site/chN.html from site/data/chN/*.json  (meta.json, notes.json, q*.json). Also builds index.html."""
import json,glob,os,sys,html
R=os.path.dirname(os.path.abspath(__file__));T=open(R+"/template.html").read()
rows=[];problems=[]
for d in sorted(glob.glob(R+"/data/ch*"),key=lambda p:int(os.path.basename(p)[2:])):
    n=os.path.basename(d);meta=json.load(open(d+"/meta.json"));mods=json.load(open(d+"/notes.json"))
    qs=[]
    for f in sorted(glob.glob(d+"/q*.json")):qs+=json.load(open(f))
    ids={m["id"] for m in mods};seen=set()
    for i,q in enumerate(qs):
        k=q["q"].strip().lower()
        if k in seen:problems.append(f"{n} Q{i+1} duplicate")
        seen.add(k)
        if len(q["o"])!=4 or q["a"] not in(0,1,2,3) or q["m"] not in ids or not q.get("e"):problems.append(f"{n} Q{i+1} malformed")
        if len(set(o.strip() for o in q["o"]))!=4:problems.append(f"{n} Q{i+1} repeated options")
    data={"id":n,"title":meta["title"],"modules":mods,"questions":qs}
    open(f"{R}/{n}.html","w").write(T.replace("__TITLE__",html.escape(meta["title"])).replace("__DATA__",json.dumps(data,ensure_ascii=False).replace("</","<\\/")))
    rows.append((n,meta["title"],len(mods),len(qs)));print(n,meta["title"],"modules",len(mods),"questions",len(qs))
li="".join(f'<a class="card" href="{n}.html"><b>{t}</b><br><span class="pg">{m} modules · {q} MCQs</span></a>' for n,t,m,q in rows)
open(R+"/index.html","w").write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>GSSSB Technical Assistant – Part B</title><style>body{{font:16px/1.5 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f4f5f7;margin:0;color:#1f2933}}main{{max-width:760px;margin:auto;padding:20px 16px}}.card{{display:block;background:#fff;border:1px solid #dde1e6;border-left:3px solid #1e3a5f;border-radius:6px;padding:14px 16px;margin:10px 0;text-decoration:none;color:inherit}}.card:hover{{border-color:#1e3a5f}}.pg{{color:#616e7c;font-size:.85rem}}h1{{font-size:1.3rem;color:#1e3a5f;letter-spacing:-.01em}}@media(prefers-color-scheme:dark){{body{{background:#15181d;color:#e4e7eb}}.card{{background:#1c2026;border-color:#2e333b;border-left-color:#9db7d5}}h1{{color:#9db7d5}}.pg{{color:#9aa5b1}}}}</style></head><body><main><h1>GSSSB Technical Assistant (Class-3) – Part B</h1>{li}</main></body></html>')
print("PROBLEMS:",*problems,sep="\n") if problems else print("No problems")
