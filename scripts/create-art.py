"""Generate the original SVG illustrations used by Creator Atlas."""
from pathlib import Path
out = Path(__file__).resolve().parents[1] / "assets"
covers = out / "covers"
covers.mkdir(exist_ok=True)
hero = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 290" fill="none">
<defs>
 <linearGradient id="front" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#c7baff"/><stop offset=".42" stop-color="#8968fa"/><stop offset="1" stop-color="#5237c3"/></linearGradient>
 <linearGradient id="side" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#7654dd"/><stop offset="1" stop-color="#392084"/></linearGradient>
 <linearGradient id="top" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f1ddff"/><stop offset="1" stop-color="#a78bff"/></linearGradient>
 <linearGradient id="card" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#a98cff"/><stop offset="1" stop-color="#5236bc"/></linearGradient>
 <radialGradient id="glow"><stop stop-color="#ac7cff" stop-opacity=".55"/><stop offset="1" stop-color="#8e58ff" stop-opacity="0"/></radialGradient>
 <filter id="blur"><feGaussianBlur stdDeviation="8"/></filter>
 <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" stroke="#b6a6ff" stroke-opacity=".19" stroke-width="1"/></pattern>
</defs>
<ellipse cx="290" cy="143" rx="190" ry="142" fill="url(#glow)"/>
<path d="M65 209 285 93 478 174 259 290Z" fill="url(#grid)" opacity=".8"/>
<ellipse cx="286" cy="239" rx="144" ry="20" fill="#120b32" opacity=".6" filter="url(#blur)"/>
<g stroke="#d8c6ff" stroke-opacity=".7" stroke-width="1.2" stroke-linejoin="round">
<path d="M135 175l30 13v43l-30-13z" fill="url(#front)"/><path d="m165 188 23-13v43l-23 13z" fill="url(#side)"/><path d="m135 175 23-13 30 13-23 13z" fill="url(#top)"/>
<path d="M191 139l30 13v79l-30-13z" fill="url(#front)"/><path d="m221 152 23-13v79l-23 13z" fill="url(#side)"/><path d="m191 139 23-13 30 13-23 13z" fill="url(#top)"/>
<path d="M247 100l30 13v118l-30-13z" fill="url(#front)"/><path d="m277 113 23-13v118l-23 13z" fill="url(#side)"/><path d="m247 100 23-13 30 13-23 13z" fill="url(#top)"/>
<path d="M303 55l30 13v163l-30-13z" fill="url(#front)"/><path d="m333 68 23-13v163l-23 13z" fill="url(#side)"/><path d="m303 55 23-13 30 13-23 13z" fill="url(#top)"/>
</g>
<path d="m123 152 65-39 42 5 101-91" stroke="#ffad78" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="m313 29 21-5-4 21" stroke="#ffad78" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(67 74) rotate(-12)"><rect x="2" y="5" width="63" height="49" rx="15" fill="#281452" opacity=".6"/><rect width="63" height="49" rx="15" fill="url(#card)" stroke="#cfb7ff"/><path d="M16 15h30a5 5 0 0 1 5 5v11a5 5 0 0 1-5 5H30l-8 6v-6h-6a5 5 0 0 1-5-5V20a5 5 0 0 1 5-5z" fill="#f5eaff"/><path d="M21 24h20" stroke="#8465e2" stroke-width="3" stroke-linecap="round"/></g>
<g transform="translate(377 129) rotate(12)"><rect x="2" y="5" width="56" height="48" rx="14" fill="#291552" opacity=".6"/><rect width="56" height="48" rx="14" fill="#ff9b68" stroke="#ffd1a9"/><path d="M17 18c4-5 9-4 12 0 4-4 9-5 13 0 7 9-8 18-13 21-5-3-20-12-12-21z" fill="#fff0df"/></g>
<g fill="#dfcfff"><path d="m390 49 2 7 7 2-7 2-2 7-2-7-7-2 7-2z"/><circle cx="104" cy="133" r="2.5"/><circle cx="415" cy="101" r="2"/></g>
</svg>'''
(out / "growth-orbit.svg").write_text(hero)
# Each symbol is drawn on a softly extruded tile.
symbols = {
 "x": '<path d="M-17-21h9l25 42H8z M16-21-16 21" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/>',
 "linkedin": '<path d="M-19 20v-28h8v28z M-19-16a4 4 0 1 0 8 0 4 4 0 1 0-8 0z M-4 20V-8h8v4c8-10 18-3 18 7v17h-8V5c0-7-10-7-10 0v15z" fill="currentColor"/>',
 "instagram": '<rect x="-22" y="-22" width="44" height="44" rx="13" stroke="currentColor" stroke-width="4"/><circle r="10" stroke="currentColor" stroke-width="4"/><circle cx="13" cy="-13" r="3" fill="currentColor"/>',
 "youtube": '<rect x="-25" y="-17" width="50" height="34" rx="11" fill="currentColor"/><path d="m-5-10 15 10-15 10z" fill="var(--tile)"/>',
 "substack": '<path d="M-20-19h40M-20-10h40M-20-1h40v22L0 9l-20 12z" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/>',
 "medium": '<path d="M-25 18V-18h7L0 3l18-21h7v36h-8V-4L0 15-17-4v22z" fill="currentColor"/>',
 "producthunt": '<path d="M-15 22v-44H3c22 0 22 30 0 30H-5v14z M-5-13v12h8c9 0 9-12 0-12z" fill="currentColor" fill-rule="evenodd"/>'
}
palettes = {
 "x": ("#36405a","#131a2e","#8594b9","#414e70","#e5ecff"),
 "linkedin": ("#559df8","#17499d","#a5d7ff","#2866bf","#eef8ff"),
 "instagram": ("#f392be","#a32e81","#ffc7a4","#bc408a","#fff0f7"),
 "youtube": ("#ff8675","#b9274e","#ffc4a9","#df4355","#fff1e8"),
 "substack": ("#ffb966","#bc542c","#ffe0a1","#d87435","#fff3dc"),
 "medium": ("#78c9ab","#226a64","#c4f0cc","#399783","#edfff5"),
 "producthunt": ("#fa9d72","#c44a47","#ffd1a1","#e36945","#fff0dc")
}
for name, (a,b,light,side,ink) in palettes.items():
 svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 132" fill="none">
 <defs>
 <linearGradient id="bg" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
 <linearGradient id="tile" x2=".8" y2="1"><stop stop-color="{light}"/><stop offset="1" stop-color="{a}"/></linearGradient>
 <pattern id="p" width="17" height="17" patternUnits="userSpaceOnUse"><path d="M17 0H0V17" stroke="white" stroke-opacity=".17"/></pattern>
 <filter id="blur"><feGaussianBlur stdDeviation="5"/></filter>
 </defs>
 <path fill="url(#bg)" d="M0 0h360v132H0z"/><path fill="url(#p)" d="M0 0h360v132H0z"/>
 <g stroke="{ink}" stroke-opacity=".24" fill="none"><ellipse cx="185" cy="70" rx="113" ry="43" transform="rotate(-14 185 70)"/><ellipse cx="185" cy="70" rx="144" ry="54" transform="rotate(-14 185 70)"/></g>
 <ellipse cx="188" cy="117" rx="64" ry="8" fill="{b}" opacity=".65" filter="url(#blur)"/>
 <g transform="translate(181 61) rotate(-12) skewX(5)">
 <rect x="-38" y="-33" width="80" height="78" rx="21" fill="{side}"/>
 <rect x="-40" y="-40" width="80" height="78" rx="21" fill="url(#tile)" stroke="{ink}" stroke-opacity=".8"/>
 <g transform="translate(0 -1)" style="color:{ink};--tile:{side}">{symbols[name]}</g>
 </g>
 <g fill="{ink}" opacity=".85"><path d="m78 38 2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/><circle cx="281" cy="88" r="3"/><circle cx="292" cy="42" r="2"/></g>
 </svg>'''
 (covers / (name + ".svg")).write_text(svg)
extras = {
 "partnership": ("#6f42c1","#30205d",'<g transform="rotate(-28)"><rect x="-43" y="-17" width="53" height="34" rx="17" stroke="#ffbf8a" stroke-width="9"/><rect x="-7" y="-17" width="53" height="34" rx="17" stroke="#ded0ff" stroke-width="9"/></g>'),
 "planning": ("#3c69bd","#202652",'<rect x="-30" y="-28" width="60" height="58" rx="10" fill="#a9baff"/><path d="M-30-12h60M-17-34v13M17-34v13" stroke="#e3e8ff" stroke-width="5" stroke-linecap="round"/><path d="m-16 7 9 9 20-22" stroke="#5140c5" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
}
for name,(a,b,shape) in extras.items():
 (covers/(name+".svg")).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 132" fill="none"><defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><pattern id="p" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M18 0H0V18" stroke="white" stroke-opacity=".14"/></pattern></defs><path d="M0 0h360v132H0z" fill="url(#g)"/><path d="M0 0h360v132H0z" fill="url(#p)"/><ellipse cx="180" cy="68" rx="125" ry="47" transform="rotate(-14 180 68)" stroke="white" stroke-opacity=".3"/><g transform="translate(180 65) rotate(-10)">{shape}</g><g fill="#e5d8ff"><path d="m83 33 2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/><circle cx="281" cy="85" r="3"/></g></svg>''')
