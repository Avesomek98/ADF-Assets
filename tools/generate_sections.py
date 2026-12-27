#!/usr/bin/env python3
"""Generate original, consistent section artwork as PNGs (Inkscape required)."""
from pathlib import Path
import subprocess, tempfile, html
ROOT=Path(__file__).resolve().parents[1]
SECTIONS={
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
"support":("SUPPORT","WSPARCIE"),
}
ORANGE="#FF8515"
def render(svg,target):
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        src=Path(d)/"graphic.svg"
        src.write_text(svg,encoding="utf-8")
        subprocess.run(["inkscape",str(src),"--export-type=png","--export-filename="+str(target)],check=True)
for slug,labels in SECTIONS.items():
    for lang,label in zip(("en","pl"),labels):
        # Transparent surroundings, restrained dark label bar, angular orange trim.
        # Solid contrast remains readable on light and dark sites.
        font_size=43 if len(label)>22 else 48
        svg=f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="116" viewBox="0 0 1200 116">
        <path d="M12 14H1159L1188 43V102H41L12 73Z" fill="#141414" fill-opacity="0.97"/>
        <path d="M12 14H41V73L70 102H41L12 73Z" fill="{ORANGE}"/>
        <path d="M70 14H1159L1188 43" fill="none" stroke="{ORANGE}" stroke-width="3"/>
        <path d="M1188 102H70" fill="none" stroke="{ORANGE}" stroke-width="3"/>
        <text x="77" y="74" font-family="DejaVu Sans" font-weight="bold" font-size="{font_size}" fill="#FFF2DE" letter-spacing="1.25">{html.escape(label)}</text>
        <path d="M1103 45H1116L1091 77H1078Z M1127 45H1140L1115 77H1102Z M1151 45H1164L1139 77H1126Z" fill="{ORANGE}"/>
        </svg>"""
        render(svg,ROOT/"sekcje"/lang/f"ADF-Section-{slug}-{lang.upper()}.png")
svg=f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="148" viewBox="0 0 1200 148">
<path d="M15 14H1185M15 134H1185" fill="none" stroke="{ORANGE}" stroke-width="3"/>
<path d="M34 28H1166L1185 47V101L1166 120H34L15 101V47Z" fill="#141414" fill-opacity=".98"/>
<text x="600" y="68" text-anchor="middle" fill="{ORANGE}" font-family="DejaVu Sans" font-size="31" font-weight="bold">ADF · AVESOMEK98</text>
<text x="600" y="102" text-anchor="middle" fill="#FFF2DE" font-family="DejaVu Sans" font-size="17" font-weight="bold">AVESOMEK DEVELOPMENT FRAMEWORK</text>
</svg>"""
render(svg,ROOT/"stopki"/"ADF-Footer-Universal.png")
