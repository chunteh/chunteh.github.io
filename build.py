#!/usr/bin/env python3
"""Builds the website from the text files in the content folder.

Run:   python3 build.py

You normally only edit files in content/ (see HOW_TO_EDIT.md).
This script needs no extra packages.
"""
import html, os, re, sys, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content")
NAV = [("index.html", "about", "about.md"), ("publications.html", "publications", None),
       ("research.html", "research", "research.md"), ("teaching.html", "teaching", "teaching.md"),
       ("code.html", "code", "code.md")]
EXT = ' target="_blank" rel="noopener"'
ICON = {
 "email": '<svg viewBox="0 0 24 24"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm9 8.2L4.5 7H4v.6l8 6.6 8-6.6V7h-.5L12 13.2z"/></svg>',
 "scholar": '<svg viewBox="0 0 24 24"><path d="M12 3 1 9l11 6 9-4.9V17h2V9L12 3zm-7 9.7V16c0 1.7 3.1 3 7 3s7-1.3 7-3v-3.3l-7 3.8-7-3.8z"/></svg>',
 "linkedin": '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3V9.5zm6.5 0h3.8v1.6h.1c.5-1 1.8-2 3.700-2 4 0 4.700 2.600 4.700 6V21h-4v-5.200c0-1.200 0-2.800-1.700-2.800s-2 1.300-2 2.700V21h-4V9.500z"/></svg>',
 "github": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-3.160 19.490c.5.090.680-.220.680-.480v-1.700c-2.780.600-3.370-1.340-3.370-1.340-.460-1.160-1.110-1.470-1.110-1.470-.910-.620.070-.610.070-.610 1 .070 1.530 1.030 1.530 1.030.890 1.530 2.340 1.090 2.910.830.090-.650.350-1.090.630-1.340-2.220-.250-4.560-1.110-4.560-4.940 0-1.090.390-1.980 1.030-2.680-.100-.250-.450-1.270.100-2.650 0 0 .840-.270 2.750 1.020a9.560 9.560 0 0 1 5 0c1.910-1.290 2.750-1.020 2.750-1.020.550 1.380.200 2.400.100 2.650.640.700 1.030 1.590 1.030 2.680 0 3.840-2.340 4.680-4.570 4.930.360.310.680.920.680 1.850v2.740c0 .270.180.580.690.480A10 10 0 0 0 12 2z"/></svg>',
 "orcid": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM8.700 17H7.300V8.800h1.400V17zM8 7.700a.900.900 0 1 1 0-1.800.900.900 0 0 1 0 1.800zM10.500 8.800h3.200c3 0 4.400 2.100 4.400 4.100 0 2.200-1.700 4.100-4.400 4.100h-3.200V8.800zm1.400 1.200v5.800h1.700c2.300 0 3-1.700 3-2.900 0-1.900-1.200-2.900-3.100-2.900h-1.600z"/></svg>',
}
SOCIAL = [("email", "Email"), ("scholar", "Google Scholar"), ("linkedin", "LinkedIn"), ("github", "GitHub"), ("orcid", "ORCID")]
KATEX = """
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
<script>
function fitEq(){document.querySelectorAll(".eq .katex-display>.katex").forEach(function(k){k.style.fontSize="";var w=k.clientWidth,s=k.scrollWidth;if(w&&s>w+1)k.style.fontSize=parseFloat(getComputedStyle(k).fontSize)*Math.max(.7,(w-2)/s)+"px"})}
document.addEventListener("DOMContentLoaded",function(){renderMathInElement(document.body,{delimiters:[{left:"$$",right:"$$",display:true},{left:"$",right:"$",display:false}],throwOnError:false});fitEq();if(document.fonts)document.fonts.ready.then(fitEq)});
window.addEventListener("resize",fitEq);
</script>"""
problems = []

def read(name):
    with open(os.path.join(CONTENT, name), encoding="utf-8") as f:
        return f.read()

# ---------- small readers for the content files ----------
def read_settings(name):
    out = {}
    for line in read(name).splitlines():
        if line.strip() and not line.lstrip().startswith("#") and ":" in line:
            k, v = line.split(":", 1)
            out[k.strip().lower()] = v.strip()
    return out

def read_publications(name):
    pubs, cur = [], None
    for n, raw in enumerate(read(name).splitlines(), 1):
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("- "):
            cur = {"links": []}
            pubs.append(cur)
            line = line[2:]
        if cur is None or ":" not in line:
            problems.append(f"publications.yml line {n}: could not read '{raw.strip()}'")
            continue
        k, v = line.split(":", 1)
        k, v = k.strip().lower(), v.strip()
        if k == "link":
            if "|" in v:
                label, url = v.split("|", 1)
                cur["links"].append((label.strip(), url.strip()))
            else:
                problems.append(f"publications.yml line {n}: a link needs the form  Label | web address")
        else:
            cur[k] = v
    for p in pubs:
        for need in ("title", "authors", "venue", "year"):
            if need not in p:
                problems.append(f"publication '{p.get('title', '?')[:50]}' has no {need}")
    return pubs

def link(text, url):
    internal = not re.match(r"(https?:)?//", url) and not url.startswith("mailto:") and not url.lower().endswith(".pdf")
    if not re.match(r"(https?:)?//|mailto:", url) and not os.path.exists(os.path.join(ROOT, url.split("#")[0])):
        problems.append(f"link to missing file: {url}")
    return f'<a href="{url}"{"" if internal or url.startswith("mailto:") else EXT}>{text}</a>'

def equation(block):
    """A $$ block. Parts separated by a line holding only \\qquad sit side by side
    on wide screens and stack on narrow ones (phones)."""
    inner = block[2:-2].strip()
    parts = [p.strip() for p in re.split(r"\n[ \t]*\\qquad[ \t]*\n", inner)]
    if len(parts) < 2 or "\\begin{" in inner:
        return '<div class="eq">' + html.escape(block, quote=False) + "</div>"
    cells = "".join("<div>$$\n" + html.escape(p, quote=False) + "\n$$</div>" for p in parts)
    return '<div class="eq row">' + cells + "</div>"

MATH = re.compile(r"\$\$.+?\$\$|(?<![\\$])\$(?!\s)[^$\n]+?(?<!\s)\$", re.S)

def inline(text):
    held = []
    def hold(m):
        held.append(html.escape(m.group(0), quote=False))
        return f"\x00{len(held) - 1}\x00"
    text = MATH.sub(hold, text).replace("\\$", "$")
    t = _inline(text)
    return re.sub("\x00(\\d+)\x00", lambda m: held[int(m.group(1))], t)

def _inline(text):
    t = html.escape(text, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: link(m.group(1), m.group(2).replace('"', "%22")), t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<i>\1</i>", t)
    return t

def markdown(text, inserts=None):
    """A small subset of Markdown: # and ## headings, > lead line, paragraphs,
    - lists, **bold**, *italic*, [text](address), and | label | main | detail | rows."""
    out, blocks = [], re.split(r"\n\s*\n", text.strip())
    for b in blocks:
        lines = [l.rstrip() for l in b.strip().splitlines()]
        first = lines[0].strip()
        if first.startswith("$$") and b.strip().endswith("$$"):
            out.append(equation(b.strip()))
        elif inserts and first in inserts:
            out.append(inserts[first])
        elif first.startswith("## "):
            out.append(f"<h2>{inline(first[3:])}</h2>")
            if len(lines) > 1: out.append(markdown("\n".join(lines[1:])))
        elif first.startswith("# "):
            out.append(f'<h1 class="page">{inline(first[2:])}</h1>')
            if len(lines) > 1: out.append(markdown("\n".join(lines[1:])))
        elif first.startswith("> "):
            out.append(f'<p class="lead">{inline(" ".join(l.lstrip("> ").strip() for l in lines))}</p>')
        elif all(l.strip().startswith("|") for l in lines):
            rows = []
            for l in lines:
                cells = [c.strip() for c in l.strip().strip("|").split("|")]
                detail = f'<div class="d">{inline(cells[2])}</div>' if len(cells) > 2 and cells[2] else ""
                main = inline(cells[1]) if len(cells) > 1 else ""
                rows.append(f"<tr><td>{inline(cells[0])}</td><td>{main}{detail}</td></tr>")
            out.append('<table class="cv">' + "".join(rows) + "</table>")
        elif all(l.strip().startswith("- ") for l in lines):
            out.append('<ul class="plain">' + "".join(f"<li>{inline(l.strip()[2:])}</li>" for l in lines) + "</ul>")
        elif any(l.strip().startswith("- ") for l in lines[1:]) and not first.startswith("- "):
            k = next(i for i, l in enumerate(lines) if l.strip().startswith("- "))
            out.append(markdown("\n".join(lines[:k])))
            out.append(markdown("\n".join(lines[k:])))
        else:
            joined = " ".join(l.strip() for l in lines)
            m = re.match(r"(Papers?):", joined)
            if m:
                out.append(f'<p class="keys"><b>{m.group(1)}:</b>{inline(joined[m.end():])}</p>')
            else:
                out.append(f"<p>{inline(joined)}</p>")
    return "\n".join(out)

# ---------- page pieces ----------
site = read_settings("site.yml")
pubs = read_publications("publications.yml")
first, _, last = site["name"].rpartition(" ")
today = datetime.date.today()

def pub_item(p, summary=False):
    e = lambda s: html.escape(s, quote=False)
    authors = e(p["authors"]).replace("C-T Chen", '<span class="me">C-T Chen</span>')
    venue = e(p["venue"]) + (", " + e(p["details"]) if p.get("details") else "") + f' ({e(p["year"])})'
    btns = []
    if p.get("pdf"):
        if not os.path.exists(os.path.join(ROOT, "assets", "pdf", p["pdf"])):
            problems.append(f"PDF not found in assets/pdf: {p['pdf']}")
        btns.append(("PDF", "assets/pdf/" + p["pdf"]))
    if p.get("doi"): btns.append(("DOI", "https://doi.org/" + re.sub(r"^https?://(dx\.)?doi\.org/", "", p["doi"])))
    if p.get("arxiv"): btns.append(("arXiv", "https://arxiv.org/abs/" + p["arxiv"].replace("arXiv:", "")))
    if p.get("code"): btns.append(("Code", p["code"]))
    btns += p["links"]
    b = "".join(f'<a class="btn" href="{html.escape(u)}"{EXT}>{e(t)}</a>' for t, u in btns)
    note = f'<div class="pn">{e(p["note"])}</div>' if p.get("note") else ""
    if summary and p.get("summary"): note += f'<div class="ps">{e(p["summary"])}</div>'
    badge = f'<span class="badge">{e(p["badge"])}</span>' if p.get("badge") else ""
    return (f'<li><div class="abbr">{badge}</div><div><div class="pt">{e(p["title"])}</div>'
            f'<div class="pa">{authors}</div><div class="pv">{venue}</div>{note}<div class="btns">{b}</div></div></li>')

def page(fname, title, body):
    nav = "".join(f'<a href="{f}"{" class=" + chr(34) + "active" + chr(34) if f == fname else ""}>{t}</a>' for f, t, _ in NAV)
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(site.get('description', ''))}">
<script>(function(){{var t;try{{t=localStorage.getItem('theme')}}catch(x){{}}if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.setAttribute('data-theme',t)}})();</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,300;0,400;0,500;1,300&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">{KATEX if "$" in body else ""}
</head><body>
<header class="nav"><div class="wrap">
<a class="brand" href="index.html"><b>{html.escape(first)}</b> {html.escape(last)}</a>
<button id="menu" aria-label="Toggle navigation">&#9776;</button>
<nav id="nav">{nav}<button id="theme" aria-label="Toggle light or dark theme" title="Toggle light/dark">&#9680;</button></nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">&copy; {today.year} {html.escape(site['name'])}. Last updated {today.strftime('%B %Y')}.</div></footer>
<script>
document.getElementById('theme').onclick=function(){{var r=document.documentElement,t=r.getAttribute('data-theme')==='dark'?'light':'dark';r.setAttribute('data-theme',t);try{{localStorage.setItem('theme',t)}}catch(x){{}}}};
document.getElementById('menu').onclick=function(){{document.getElementById('nav').classList.toggle('open')}};
</script>
</body></html>
"""
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(doc)

# ---------- home ----------
social = []
for key, label in SOCIAL:
    if site.get(key):
        url = "mailto:" + site[key] if key == "email" else html.escape(site[key])
        social.append(f'<a href="{url}"{"" if key == "email" else EXT}>{ICON[key]}{label}</a>')
has_photo = os.path.exists(os.path.join(ROOT, "assets", "img", "profile.jpg"))
photo = f'<div class="photo"><img src="assets/img/profile.jpg" alt="{html.escape(site["name"])}"></div>' if has_photo else ""
selected = ('<h2>Selected Publications <small>[<a href="publications.html">full list</a>]</small></h2>\n<ol class="pubs">'
            + "".join(pub_item(p, summary=True) for p in pubs if p.get("selected", "").lower() in ("yes", "true")) + "</ol>")
about = read("about.md")
bio, marker, rest = about.partition("{{selected_publications}}")
page("index.html", f'{site["name"]} | {site.get("tagline", "")}'.rstrip(" |"), f"""
<h1 class="title"><b>{html.escape(first)}</b> {html.escape(last)}</h1>
<p class="sub"><b>{html.escape(site.get("role", ""))}</b></p>
<p class="sub"><b>{html.escape(site.get("affiliation", ""))}</b></p>
<div class="social">{"".join(social)}</div>
<div class="about">{photo}
{markdown(bio)}
</div>
{selected if marker else ""}
{markdown(rest) if rest.strip() else ""}""")

# ---------- publications ----------
out, year = [], None
for p in pubs:
    if p["year"] != year:
        if year is not None: out.append("</ol>")
        year = p["year"]
        out.append(f'<h2 class="year">{html.escape(year)}</h2><ol class="pubs">')
    out.append(pub_item(p))
out.append("</ol>")
scholar = f' See also <a href="{html.escape(site["scholar"])}"{EXT}>Google Scholar</a>.' if site.get("scholar") else ""
page("publications.html", f'Publications | {site["name"]}',
     f'<h1 class="page">Publications</h1>\n<p class="lead">Journal articles, preprints, patent applications, and theses in reverse chronological order.{scholar}</p>\n' + "".join(out))

# ---------- the other pages ----------
for fname, label, src in NAV:
    if src and fname != "index.html":
        page(fname, f'{label.capitalize()} | {site["name"]}', markdown(read(src)))

print(f"Built {len(NAV)} pages with {len(pubs)} publications.")
if problems:
    print("\nPlease check:")
    for x in dict.fromkeys(problems): print("  -", x)
    sys.exit(1)
