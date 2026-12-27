import json,re,sys,datetime,collections
TODAY="2026-12-27"; TO="2027-01-26"; MAXD="2027-12-27"
STOP=set("vs the and with presents sf sketchfest san francisco golden state basketball men s women mens womens a of in at live tour jose sharks cardinal bears cal 2027 show".split())
def toks(s):
    t=re.findall(r"[a-z0-9]+",s.lower().replace("'",""))
    return set(x for x in t if x not in STOP)
def slug(s): return re.sub(r"-+","-",re.sub(r"[^a-z0-9]+","-",s.lower().replace("'","").replace("&","and"))).strip("-")
def run(key,modfile,area,override=None):
    doc=json.load(open(key+".json"))
    ns={}; exec(open(modfile).read(),ns)
    venues={v["name"]:v for v in doc["venues"]}
    for n,v in ns["NEWV"].items():
        if n not in venues: doc["venues"].append(dict(name=n,**v)); venues[n]=doc["venues"][-1]
    ev=doc["events"]; before=len(ev)
    # drop past
    ev=[e for e in ev if (e.get("end") or e["d"])>=TODAY and e["d"]<=MAXD]
    past=before-len(ev)
    added=0; updated=0; newv=set()
    for x in ns["E"]:
        x={k:v for k,v in x.items() if v is not None}
        if (x.get("end") or x["d"])<TODAY: continue
        if x["v"] not in venues: print("NO VENUE",x["v"],x["n"]); continue
        tx=toks(x["n"]); match=None
        for e in ev:
            if e["v"]!=x["v"]: continue
            if not (e["d"]==x["d"] or (e.get("end") and e["d"]<=x["d"]<=e["end"])): continue
            te=toks(e["n"])
            if not tx or not te: continue
            inter=len(tx&te)
            if inter==0: continue
            if not (inter/len(tx|te)>=0.34 or tx<=te or te<=tx): continue
            ts=(e["t"],x["t"])
            if all(t not in ("See listing","All day") for t in ts) and e["t"]!=x["t"]:
                # different showtimes; but a same-day multi-day run counts as match
                if e["d"]==x["d"]: continue
            match=e; break
        if match:
            ch=False
            if match["t"] in ("See listing",) and x["t"] not in ("See listing",) and match["d"]==x["d"] and not match.get("end"):
                match["t"]=x["t"]; match["u"]=x["u"]; match["s"]=x["s"]; ch=True
            if "p" not in match and "p" in x and match["d"]==x["d"]: match["p"]=x["p"]; match["u"]=x["u"]; match["s"]=x["s"]; ch=True
            updated+=ch; continue
        v=venues[x["v"]]
        e=dict(x); e["town"]=v["town"]; e["lat"]=v["lat"]; e["lng"]=v["lng"]
        same=[y for y in ev+[] if y["v"]==x["v"] and y["d"]==x["d"] and toks(y["n"])==tx]
        base=slug(x["v"])+"-"+x["d"]+"-"
        e["id"]=base+(slug(x["t"])+"-" if x["t"] not in("See listing","All day") else "")+slug(x["n"])
        ids={y["id"] for y in ev}
        if e["id"] in ids: print("DUP ID",e["id"]); continue
        if e["c"]!="sports": e.pop("sp",None)
        ev.append(e); added+=1
    if override: override(ev)
    ev.sort(key=lambda e:(e["d"],e["t"],e["n"]))
    ids=[e["id"] for e in ev]; assert len(ids)==len(set(ids))
    for e in ev:
        assert all(k in e for k in("town","lat","lng","id","d","t","n","v","c","u","s")),e
        for k,vv in e.items():
            if isinstance(vv,str) and k!="u": assert "\u2014" not in vv and "--" not in vv,(k,vv)
    assert len(ev)<400
    usedv={e["v"] for e in ev}
    doc["events"]=ev
    doc["updatedAt"]=datetime.datetime.now(datetime.UTC).replace(tzinfo=None).replace(microsecond=0).isoformat()+"Z"
    doc["window"]={"from":TODAY,"to":TO}; doc["area"]=area
    out={"updatedAt":doc["updatedAt"],"window":doc["window"],"area":area,"venues":doc["venues"],"events":ev}
    json.dump(out,open("/home/claude/paseos/out_"+key+".json","w"),ensure_ascii=False)
    print(key,"before",before,"past dropped",past,"added",added,"updated",updated,"total",len(ev))
    print(collections.Counter(e["c"] for e in ev))
def sjfix(ev):
    for e in ev:
        if e["v"]=="Levi's Stadium" and e["d"]=="2027-01-03" and "Eagles" in e["n"]:
            e["t"]="1:25 PM"; e["u"]="https://www.49ers.com/schedule/2026/"
run("sf","new_sf.py","San Francisco, CA")
run("sj","new_sj.py","San Jose, CA",sjfix)
