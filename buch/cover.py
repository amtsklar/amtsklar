"""Erzeugt cover-{de,en}.svg (1600x2560). Aufruf: cover.py <sprache> <autor> <ziel>"""
import sys, html
lang, autor, out = sys.argv[1:4]
T = {
 'de': dict(t=['ALLE','ARSCHLÖCHER','WIEDER'], s=[250,186,250], sub=['Schwierige Verwandte zähmen leicht gemacht'], tag=['Das Überlebensbuch für Weihnachten, Ostern','und jeden anderen Feiertag'], name='ONKEL PETER'),
 'en': dict(t=['HOME','FOR THE','ASSHOLES'], s=[270,190,250], sub=['How to Tame Difficult Relatives,'], tag=['Survive Every Holiday,','and Still Get Dessert'], name='UNCLE PETE'),
}[lang]
y=300; title=''
for i,(w,s) in enumerate(zip(T['t'],T['s'])):
    y += int(s*0.5) if i else 0
    title += f'<text x="800" y="{y}" font-size="{s}" font-weight="900" fill="{"#FFD23F" if ("ARSCH" in w or "ASS" in w) else "#FFF6E5"}" text-anchor="middle" letter-spacing="-4">{w}</text>'
    y += int(s*0.55)
y += 20
sub=''
for l in T['sub']: sub+=f'<text x="800" y="{y}" font-size="64" font-weight="700" fill="#FFF6E5" text-anchor="middle">{l}</text>'; y+=80
for l in T['tag']: sub+=f'<text x="800" y="{y}" font-size="{64 if lang=="en" else 54}" font-weight="{700 if lang=="en" else 500}" fill="#FFF6E5" text-anchor="middle">{l}</text>'; y+=(80 if lang=="en" else 70)
flakes=''.join(f'<circle cx="{(i*i*137+i*211)%1600}" cy="{(i*509)%2500}" r="{5+i%4*3}" fill="#fff" opacity=".22"/>' for i in range(46))
a = '' if autor.startswith('[') else html.escape(autor)
# Der Kaktus sagt etwas (Spruch kommt auch im Buch vor)
spruch = {'de':['Ich sag','ja nur.'],'en':['I’m just','saying.']}[lang]
extra = '<g><path d="M1085 1390 L1000 1545 L1195 1400 z" fill="#FFF6E5"/><rect x="1030" y="1150" width="460" height="270" rx="70" fill="#FFF6E5"/>'+''.join(f'<text x="1260" y="{1268+k*96}" font-size="88" font-weight="800" fill="#14251D" text-anchor="middle">{w}</text>' for k,w in enumerate(spruch))+'</g>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 2560" width="1600" height="2560" font-family="Inter, sans-serif">
<rect width="1600" height="2560" fill="#A3182B"/>{flakes}
<g id="kaktus" transform="translate(120 420) scale(.85)">
 <ellipse cx="800" cy="2235" rx="430" ry="34" fill="#6E0E1C"/>
 <path d="M560 1650 q-190 0 -190 -190 v-70 a62 62 0 0 1 124 0 v60 q0 76 90 76 z" fill="#1F6B4A"/>
 <path d="M1040 1740 q190 0 190 -190 v-130 a62 62 0 0 0 -124 0 v120 q0 76 -90 76 z" fill="#1F6B4A"/>
 <path d="M560 2010 V1420 a240 240 0 0 1 480 0 V2010 z" fill="#2A8A5F"/>
 <g stroke="#1F6B4A" stroke-width="12" stroke-linecap="round"><path d="M680 1270 V1980"/><path d="M800 1200 V1980"/><path d="M920 1270 V1980"/></g>
 <g stroke="#FFF6E5" stroke-width="9" stroke-linecap="round">
 {''.join(f'<path d="M{x-16} {yy-12} L{x} {yy} L{x+16} {yy-12}" fill="none"/>' for x,yy in [(620,1720),(740,1760),(860,1720),(980,1760),(620,1880),(740,1910),(860,1880),(980,1910),(430,1450),(1168,1480),(1168,1580)])}</g>
 <path d="M600 1400 L725 1448" stroke="#14251D" stroke-width="26" stroke-linecap="round"/><path d="M1000 1400 L875 1448" stroke="#14251D" stroke-width="26" stroke-linecap="round"/>
 <circle cx="690" cy="1500" r="44" fill="#fff"/><circle cx="910" cy="1500" r="44" fill="#fff"/><circle cx="702" cy="1508" r="20" fill="#14251D"/><circle cx="898" cy="1508" r="20" fill="#14251D"/>
 <path d="M700 1640 Q800 1580 900 1640" stroke="#14251D" stroke-width="22" fill="none" stroke-linecap="round"/>
 <path d="M640 1215 L800 1010 L960 1215 Q800 1165 640 1215 z" fill="#E8374D"/><circle cx="800" cy="1010" r="42" fill="#fff"/><rect x="610" y="1190" width="380" height="66" rx="33" fill="#fff"/>
 <path d="M510 2000 H1090 L1040 2235 H560 z" fill="#FFD23F"/><rect x="480" y="1965" width="640" height="78" rx="16" fill="#F2B705"/>
 <rect x="600" y="2085" width="400" height="92" rx="10" fill="#FFF6E5"/><text x="800" y="2148" font-size="50" font-weight="800" fill="#14251D" text-anchor="middle">{T["name"]}</text>
</g>
{title}{sub}
{extra}
<text x="800" y="2480" font-size="76" font-weight="700" fill="#FFF6E5" text-anchor="middle">{a}</text></svg>'''
open(out,'w').write(svg)
