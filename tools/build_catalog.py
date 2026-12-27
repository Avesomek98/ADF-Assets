#!/usr/bin/env python3
"""Build a machine-readable asset manifest and human-readable media list."""
from pathlib import Path
import json, struct
ROOT=Path(__file__).resolve().parents[1]
sections={
"about":("ABOUT","O MODZIE"),
"recommended":("RECOMMENDED","POLECANE"),
"how-to-use":("HOW TO USE IT","INSTRUKCJA"),
"settings":("SETTINGS","USTAWIENIA"),
"first-steps":("FIRST STEPS","PIERWSZE KROKI"),
"controls":("CONTROLS","STEROWANIE"),
"does-not-fit":("WHAT DOES NOT FIT","CO SIĘ NIE ZMIEŚCI"),
"features":("FEATURES","FUNKCJE"),
"requirements":("REQUIREMENTS","WYMAGANIA"),
"installation":("INSTALLATION","INSTALACJA"),
"configuration":("CONFIGURATION","KONFIGURACJA"),
"compatibility":("COMPATIBILITY","KOMPATYBILNOŚĆ"),
"known-issues":("KNOWN ISSUES","ZNANE PROBLEMY"),
"changelog":("CHANGELOG","LISTA ZMIAN"),
"faq":("FAQ","FAQ"),
"credits":("CREDITS","AUTORZY I PODZIĘKOWANIA"),
"support":("SUPPORT","WSPARCIE")}
old={}
if (ROOT/"assets.json").exists():
    old=json.loads((ROOT/"assets.json").read_text(encoding="utf-8"))
base=old.get("base_url")
if base and not base.endswith("/"): base += "/"
previous={a["path"]:a for a in old.get("assets",[])}
assets=[]
def add(id,path,category,title,lang="both",transparent=False,mod="all",tags=()):
    p=ROOT/path
    if not p.is_file():return False
    with p.open("rb") as f:
        header=f.read(29)
    if header[:8]!=b"\x89PNG\r\n\x1a\n":raise ValueError(path)
    w,h=struct.unpack(">II",header[16:24])
    assets.append(dict(id=id,path=path,category=category,title=title,language=lang,mod=mod,width=w,height=h,transparent=transparent,tags=list(tags)))
    return True
add("adf-banner","naglowki/ADF-AVESOMEK98-Banner.png","banner","ADF · AVESOMEK98",tags=["profile","header","branding"])
add("adf-banner-alpha","naglowki/ADF-Banner-Transparent.png","banner","ADF · transparent banner",transparent=True,tags=["profile","header","overlay"])
add("adf-header","naglowki/ADF-Header.png","banner","ADF original header")
add("adf-logo","logo/ADF-Logo.png","logo","ADF original logo")
for p in sorted((ROOT/"ikony").glob("ADF-Icon-*.png")):
    add(p.stem.lower(),p.relative_to(ROOT).as_posix(),"icon",p.stem,tags=["avatar","modloader"])
for slug,labels in sections.items():
    for lang,label in zip(("en","pl"),labels):
        add(f"section-{slug}-{lang}",f"sekcje/{lang}/ADF-Section-{slug}-{lang.upper()}.png","section",label,lang,True,tags=[slug,"description"])
add("footer-universal","stopki/ADF-Footer-Universal.png","footer","ADF · universal footer",transparent=True,tags=["footer","credits"])
for id,name,title,alpha,tags in [
    ("signature-graphite","ADF-Signature-Graphite","Developed with ADF · graphite",False,["signature","banner"]),
    ("footer-nexus","ADF-Nexus-stopka","Developed with ADF · for dark pages",True,["signature","footer"]),
    ("signature-white","ADF-Signature-Transparent-WhiteText","Developed with ADF · white text, dark pages",True,["signature"]),
    ("signature-dark","ADF-Signature-Transparent-DarkText","Developed with ADF · dark text, light pages",True,["signature"]),
    ("signature-white-small","ADF-Signature-WhiteText-600x59","Developed with ADF · small, dark pages",True,["signature","small"]),
    ("signature-dark-small","ADF-Signature-DarkText-600x59","Developed with ADF · small, light pages",True,["signature","small"])]:
    add(id,f"stopki/{name}.png","footer",title,transparent=alpha,tags=tags)
# Optional user-added graphics: preserve exact original names; update metadata manually for special assets.
known={a["path"] for a in assets}
for folder,category in [("naglowki","banner"),("stopki","footer"),("logo","logo"),("ikony","icon")]:
    for p in sorted((ROOT/folder).glob("*.png")):
        path=p.relative_to(ROOT).as_posix()
        if path not in known and not any(x in p.stem.lower() for x in ["dev","debug","live-helper","live helper"]):
            prior=previous.get(path,{})
            add(prior.get("id",p.stem.lower()),path,category,prior.get("title",p.stem),prior.get("language","both"),prior.get("transparent",False),prior.get("mod","all"),prior.get("tags",[]))
pending=[{"path":p,"reason":"Import the original file from Data/Branding; do not generate or rename a replacement."} for p in ["naglowki/ADF-Header.png","logo/ADF-Logo.png"] if not (ROOT/p).is_file()]
data={"schema_version":1,"brand":"ADF — Avesomek Development Framework","base_url":base,"url_rule":"Join the real published HTTPS base URL ending in / with asset.path. Never invent or publish unverified URLs.","assets":assets,"pending_imports":pending,"existing_external_assets":old.get("existing_external_assets",[]),"notes":["Developer-only icons are excluded."]}
(ROOT/"assets.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
rows=["# MEDIA — ADF Assets","","Direct public URLs: use the actual deployed HTTPS base URL plus each relative path. Before publishing, verify that each URL returns an image (HTTP 200, image/*). No live GitHub Pages URL is configured yet." if not base else f"Configured base URL: {base}. Verify each URL before publication.","","| Asset | Language | Path / URL |","|---|---|---|"]
for a in assets:
    path=a["path"]
    rows.append(f'| {a["title"]} | {a["language"]} | `{base+path if base else path}` |')
if pending: rows+=["","## Pending originals"]+[f'- `{p["path"]}`: {p["reason"]}' for p in pending]
if data["existing_external_assets"]: rows+=["","## Already hosted on Nexus"]+[f'- {x["note"]} `{x["path"]}`: {x["url"]}' for x in data["existing_external_assets"]]
(ROOT/"MEDIA.md").write_text("\n".join(rows)+"\n",encoding="utf-8")
print(f"{len(assets)} assets, {len(pending)} pending imports")
