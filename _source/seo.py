"""SEO pass — run after every build (build.py calls it last).

Adds to every page: canonical, robots, Open Graph + Twitter tags, JSON-LD
structured data, lazy-loading for below-the-fold images.
Writes sitemap.xml, robots.txt and _headers (Cloudflare Pages cache rules).

When the domain is final, change SITE below and run build.py again.
"""
import os, re, json, glob, html, datetime, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "site"))
from common import mnav as _mnav, mega_menu as _mega, mnav_svc as _msvc  # menus
from blog_posts import POSTS as BLOG
BLOG_BY = {b["slug"]: b for b in BLOG}

SITE = "https://sorvel.agency"          # <- final domain, no trailing slash
BRAND = "Sorvel Agency"
LINKEDIN = "https://www.linkedin.com/company/sorvel"
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HERE, "..", "website"))
TODAY = datetime.date.today().isoformat()
NOINDEX = {"404.html"}
# case studies open to Google (owner's OK, Dec 2026). Titles lead with the service and industry, not the client's name.
OPEN_CASES = {
    "work/valhalla-capital.html": "Private Credit Website Design in Webflow: Case Study | Sorvel",
    "work/ci-isac.html": "Cyber Security Website Redesign: CI-ISAC Case Study | Sorvel",
    "work/visit-pemba.html": "Tourism Website Design Case Study: Visit Pemba | Sorvel",
    "work/salinas-defense.html": "Law Firm Landing Page Design: Bilingual Case Study | Sorvel",
    "work/awswrap.html": "Car Wrap Website With Price Calculator: Case Study | Sorvel",
}
def closed(rel): return rel in NOINDEX or (NOINDEX_CASES and rel.startswith("work/") and rel not in OPEN_CASES)
NOINDEX_CASES = True  # all case studies (work/*) kept out of Google: they ranked for client brand searches
START, END = "<!-- seo -->", "<!-- /seo -->"
GLASS_V = 5  # bump after editing css/glass.css or js/glass.js
CASE_V = 17
GA_ID = "G-GTWR6JZ7YT"
GA_HEAD = ('  <script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
           'var c=null;try{c=localStorage.getItem("sv-consent")}catch(e){}'
           'gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:c==="yes"?"granted":"denied"});'
           'gtag("js",new Date());gtag("config","' + GA_ID + '");'
           # load gtag.js only after the first scroll, tap or key press (or 5 s after load), so it never slows the first paint
           '(function(){var d=0;function l(){if(d)return;d=1;var s=document.createElement("script");s.async=1;s.src="https://www.googletagmanager.com/gtag/js?id=' + GA_ID + '";document.head.appendChild(s);}'
           '["scroll","pointerdown","keydown","touchstart"].forEach(function(e){addEventListener(e,l,{once:true,passive:true})});'
           'addEventListener("load",function(){setTimeout(l,5000)});})();</script>\n')
# small cookie banner: shown until the visitor answers; choice kept in localStorage
GA_BANNER = (
    '  <div class="ck" id="ck" hidden role="dialog" aria-label="Cookie choice"><p>We use analytics cookies to see which pages help visitors. <a href="/privacy">Privacy</a></p>'
    '<div class="ck__b"><button type="button" data-ck="no">Decline</button><button type="button" data-ck="yes" class="ck__ok">Accept</button></div></div>\n'
    '  <style>.ck{position:fixed;left:16px;bottom:16px;z-index:60;max-width:360px;padding:14px 16px;border-radius:16px;background:rgba(20,21,26,.92);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border:1px solid rgba(242,239,234,.12);color:#F2EFEA;font:14px/1.45 Inter,system-ui,sans-serif;box-shadow:0 12px 40px rgba(0,0,0,.4)}'
    '.ck p{margin:0 0 10px}.ck a{color:#EBEBEB}.ck__b{display:flex;gap:8px}.ck button{flex:1;padding:9px 12px;border-radius:999px;border:1px solid rgba(242,239,234,.2);background:transparent;color:#F2EFEA;font:inherit;font-weight:600;cursor:pointer}'
    '.ck button.ck__ok{background:#FFFFFF;border-color:#FFFFFF}.ck button:hover{filter:brightness(1.12)}@media (max-width:760px){.ck{left:12px;right:84px;bottom:12px;max-width:none}}</style>\n'
    '  <script>(function(){var b=document.getElementById("ck"),c=null;try{c=localStorage.getItem("sv-consent")}catch(e){}if(!b||c)return;b.hidden=false;'
    'b.addEventListener("click",function(e){var v=e.target.getAttribute&&e.target.getAttribute("data-ck");if(!v)return;try{localStorage.setItem("sv-consent",v)}catch(e){}'
    'if(v==="yes"&&window.gtag)gtag("consent","update",{analytics_storage:"granted"});b.remove();});})();</script>\n')
WA_FAB = ('  <a class="wa-fab" href="https://wa.me/34643439737?text=Hi%20Mykola%2C%20I%27m%20interested%20in%20a%20website%20project." target="_blank" rel="noopener" aria-label="Chat on WhatsApp" data-track="WhatsApp">'
          '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.9-1.7l-.4-.2-3.8 1.2 1.2-3.7-.3-.4a10.4 10.4 0 0 1-1.6-5.6C5.2 10 10 5.3 16 5.3S26.8 10 26.8 15.8 22 26.4 16 26.4zm5.9-7.8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.7c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.2 1.1-1.2 2.8 1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 2.2.9 3 1 4.1.8.7-.1 1.9-.8 2.2-1.5s.3-1.3.2-1.5c-.1-.1-.3-.2-.6-.4z"/></svg>'
          '<span class="wa-fab__tip">Chat on WhatsApp</span></a>')
IMG_V = 2  # bump after replacing case images (img/ is cached for a week)
IMG_FRESH = "noir|skyli|open-select|copliancy|visit-pemba|agentur|mutmachbuch|wehike|college-classics"  # bump after editing css/case.css
PAGES_V = 41
APPLE, APPLE_V = True, 11  # Apple-style layer (css/apple.css); False = roll back
MOBILE_V = 5  # bump after editing css/mobile.css
BRAND_V = 2  # bump after replacing logo / favicon files
# other assets that change: bump the number after editing the file
ASSET_V = {"js/stage.js": 2, "css/stage.css": 1, "js/journey.js": 1, "css/journey.css": 1, "js/estimate.js": 1, "css/estimate.css": 1, "js/pages.js": 18, "js/studio.js": 1, "js/voices.js": 1, "js/proof.js": 1, "js/orbit.js": 2, "js/ring.js": 4, "js/work.js": 2, "css/style.css": 12, "js/main.js": 38, "js/services.js": 1, "css/xp.css": 7, "js/scenes.js": 24, "js/xp.js": 10, "js/dots.js": 4, "css/hero.css": 4, "js/case.js": 14, "js/fx.js": 19, "js/svc.js": 18, "css/svc.css": 7}

# Search titles (aim for under ~60 characters). Case studies are generated from the page.
POPULAR = [("saas-website-design", "SaaS website design"), ("fintech-website-design", "Fintech website design"),
           ("webflow-agency", "Webflow agency"), ("wordpress-to-webflow-migration", "WordPress to Webflow migration")]

TITLES = {
    "about.html": "About Sorvel | Web Design and Development Studio",
    "contact.html": "Get a Website Quote in 24 Hours | Sorvel",
    "pricing.html": "Website Design Pricing | Fixed Project Prices | Sorvel",
    "process.html": "Website Design Process: From Brief to Launch | Sorvel",
    "reviews.html": "Client Reviews | Website Design by Sorvel",
    "work.html": "Website and Product Design Portfolio | Sorvel",
    "services/websites.html": "Website Design and Development Services | Sorvel",
    "services/brand-identity.html": "Brand Identity Design Services for Startups | Sorvel",
    "services/landing-pages.html": "Landing Page Design Services | Fixed Price | Sorvel",
    "services/migrations.html": "Website Migration Services | Keep Your SEO | Sorvel",
    "services/product-design.html": "SaaS Product Design and UI/UX Agency | Sorvel",
}

def clean_url(rel):
    if rel == "index.html": return SITE + "/"
    return SITE + "/" + rel[:-5]

def text(s): return re.sub(r"\s+([.,;:!?])", r"\1", re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))).strip()

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": BRAND, "alternateName": ["Sorvel", "sorvel.agency"], "disambiguatingDescription": "The web design and development agency at sorvel.agency, founded by Mykola Tanasiichuk. Not affiliated with other companies that use the name Sorvel.", "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/img/brand/logo-512.png", "width": 512, "height": 512},
       "image": SITE + "/img/og/sorvel.jpg",
       "description": "Design and development studio for startups and growing businesses, across every industry, from SaaS, fintech and e-commerce to real estate, healthcare, legal and travel. Websites, online stores, web and mobile apps, product UI and brand identity, built in Webflow, Framer, WordPress, Shopify and Next.js.",
       "founder": {"@id": SITE + "/#founder"}, "sameAs": [LINKEDIN, "https://www.upwork.com/freelancers/mykola888", "https://www.fiverr.com/tanasiychuk8", "https://www.behance.net/tanasiichuk8", "https://dribbble.com/koliafree11"],
       "knowsAbout": ["Web design", "UI/UX design", "Product design", "Brand identity", "Webflow", "Framer", "WordPress", "Shopify", "Next.js", "Web app development", "Mobile app development", "Website migration", "SEO", "Answer engine optimization", "Figma"],
       "areaServed": "Worldwide"}
PERSON = {"@type": "Person", "@id": SITE + "/#founder", "name": "Mykola Tanasiichuk", "jobTitle": "Founder, Design Lead",
          "image": SITE + "/img/team/mykola.webp", "worksFor": {"@id": SITE + "/#org"},
          "sameAs": ["https://www.behance.net/tanasiichuk8", "https://dribbble.com/koliafree11", "https://www.upwork.com/freelancers/mykola888", "https://www.fiverr.com/tanasiychuk8"]}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": BRAND, "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en"}

def section_name(rel):
    if rel.startswith("work/"): return ("Work", SITE + "/work")
    if rel.startswith("services/"): return ("Services", SITE + "/#services")
    if rel.startswith("blog/"): return ("Blog", SITE + "/blog")
    return None

def _div_block(s, start):
    """Return the end index of the <div> that opens at `start` (simple depth count)."""
    depth, i = 0, start
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        depth += 1 if m.group(0) != "</div>" else -1
        if depth == 0:
            return start + m.end()
    raise ValueError("unclosed div")

def _svc_mobile(s):
    st = s.index('<div class="svc__stage" aria-hidden="true">')
    stage = s[st:_div_block(s, st)]
    vis = []
    for m in re.finditer(r'<div class="vis[ "]', stage):
        vis.append(stage[m.start():_div_block(stage, m.start())])
    def clone(i):
        v = vis[i]
        if "is-on" not in v.split(">", 1)[0]:
            v = v.replace('class="vis ', 'class="vis is-on ', 1)
        v = re.sub(r'id="([^"]+)"', lambda m: f'id="{m.group(1)}-m{i}"', v)
        v = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}-m{i})', v)
        v = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{m.group(1)}-m{i}"', v)
        return f'<div class="svc__stage svc__stage--m" aria-hidden="true">{v}</div>'
    n = [0]
    def put(m):
        i = n[0]; n[0] += 1
        return m.group(0) + (clone(i) if i < len(vis) else "")
    return re.sub(r'<div class="svc__body"><div>', put, s)

INLINE_CSS = {"index.html"}
def process(path):
    rel = os.path.relpath(path, W).replace(os.sep, "/")
    s = open(path, encoding="utf-8").read()
    # undo the stylesheet bundle from a previous build (index.html is edited in place), then rebundle below
    s = re.sub(r'([ \t]*)<link rel="stylesheet" href="((?:\.\./)*)css/b-[0-9a-f]+\.css" data-css="([^"]+)" />\n?',
               lambda m: "".join(f'{m.group(1)}<link rel="stylesheet" href="{m.group(2)}css/{n}" />\n' for n in m.group(3).split()), s)
    s = re.sub(r'([ \t]*)<style data-css="([^"]+)">.*?</style>\n?',
               lambda m: "".join(f'{m.group(1)}<link rel="stylesheet" href="css/{n}" />\n' for n in m.group(2).split()), s, flags=re.S)
    s = re.sub(r"[ \t]*" + re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    if rel in TITLES:
        s = re.sub(r"<title>.*?</title>", "<title>" + html.escape(TITLES[rel], quote=False) + "</title>", s, count=1, flags=re.S)
    elif rel.startswith("work/"):
        nm = re.search(r"<title>([^:|]*?)(?: case study|:)", s)
        ey = re.search(r'class="eyebrow"[^>]*>(.*?)</p>', s)
        if nm and ey:
            ind = text(ey.group(1)).split("·")[0].strip()
            s = re.sub(r"<title>.*?</title>", f"<title>{nm.group(1)}: {ind.lower() if ind[:1].isupper() and not ind.isupper() else ind} website case study | Sorvel</title>", s, count=1, flags=re.S)
    if rel in OPEN_CASES: s = re.sub(r"<title>.*?</title>", "<title>" + html.escape(OPEN_CASES[rel], quote=False) + "</title>", s, count=1, flags=re.S)
    if rel.startswith("work/"): s = re.sub(r'(data-count="([^"]+)"[^>]*>)0<', r"\1\2<", s)  # real numbers for crawlers; case.js animates them
    title = text(re.search(r"<title>(.*?)</title>", s, re.S).group(1))
    dm = re.search(r'<meta name="description" content="(.*?)"', s)
    desc = html.unescape(dm.group(1)) if dm else ""
    h1m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S); h1 = text(h1m.group(1)) if h1m else title
    ey = re.search(r'<p class="eyebrow" data-intro[^>]*>(.*?)</p>', s)
    svc_name = text(ey.group(1)).replace("Service · ", "") if ey and rel.startswith("services/") else ""
    url = clean_url(rel)
    is_case = rel.startswith("work/"); is_service = rel.startswith("services/"); is_post = rel.startswith("blog/")
    slug = os.path.basename(rel)[:-5]
    og = f"{SITE}/img/og/{slug}.jpg" if (is_case or is_post) and os.path.exists(f"{W}/img/og/{slug}.jpg") else f"{SITE}/img/og/sorvel.jpg"
    E = lambda v: html.escape(v, quote=True)

    tags = []
    if closed(rel):
        tags.append('<meta name="robots" content="noindex, follow" />')
    else:
        tags += [f'<link rel="canonical" href="{url}" />',
                 '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />']
    if '<meta name="theme-color"' not in s:
        tags.append('<meta name="theme-color" content="#050505" />')
    tags += ['<meta name="author" content="Mykola Tanasiichuk" />',
             f'<meta property="og:type" content="{"article" if is_case or is_post else "website"}" />',
             f'<meta property="og:site_name" content="{BRAND}" />', '<meta property="og:locale" content="en_US" />',
             f'<meta property="og:title" content="{E(title)}" />', f'<meta property="og:description" content="{E(desc)}" />',
             f'<meta property="og:url" content="{url}" />', f'<meta property="og:image" content="{og}" />',
             '<meta property="og:image:width" content="1200" />', '<meta property="og:image:height" content="630" />',
             f'<meta property="og:image:alt" content="{E(h1)}" />',
             '<meta name="twitter:card" content="summary_large_image" />', f'<meta name="twitter:title" content="{E(title)}" />',
             f'<meta name="twitter:description" content="{E(desc)}" />', f'<meta name="twitter:image" content="{og}" />']

    graph = [ORG, WEBSITE]
    if rel not in NOINDEX:
        page = {"@type": "AboutPage" if rel == "about.html" else ("ContactPage" if rel == "contact.html" else "WebPage"),
                "@id": url + "#webpage", "url": url, "name": title, "description": desc, "isPartOf": {"@id": SITE + "/#website"},
                "inLanguage": "en", "primaryImageOfPage": og}
        if rel != "index.html":
            crumbs = [("Home", SITE + "/")]
            sec = section_name(rel)
            if sec: crumbs.append(sec)
            crumbs.append((svc_name if svc_name else h1 if len(h1) < 70 else title.split("|")[0].strip(), url))
            bc = {"@type": "BreadcrumbList", "@id": url + "#breadcrumb",
                  "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}
            page["breadcrumb"] = {"@id": url + "#breadcrumb"}; graph.append(bc)
        else:
            page["about"] = {"@id": SITE + "/#org"}
        graph.append(page)
        if rel in ("index.html", "about.html"): graph.append(PERSON)
        if is_service:
            graph.append({"@type": "Service", "@id": url + "#service", "name": svc_name or h1, "serviceType": title.split("|")[0].strip(),
                          "description": desc, "provider": {"@id": SITE + "/#org"}, "areaServed": "Worldwide", "url": url})
            pm = re.search(r'sprice__num">(<small>from</small>)?<b>\$([\d,]+)</b><span>([^<]*)</span>', s)
            if pm:
                graph[-1]["offers"] = {"@type": "Offer", "price": pm.group(2).replace(",", ""), "priceCurrency": "USD",
                                       "description": ("From " if pm.group(1) else "") + "$" + pm.group(2) + (" " + pm.group(3) if pm.group(3) else ""), "url": url}
        if is_post and slug in BLOG_BY:
            b = BLOG_BY[slug]
            tags.insert(0, f'<meta property="article:published_time" content="{b["date"]}T09:00:00+01:00" />')
            graph.append(PERSON)
            graph.append({"@type": "BlogPosting", "@id": url + "#article", "headline": b["h1"], "description": desc, "image": [og, f"{SITE}/img/blog/{b['cover'][0]}.webp"],
                          "datePublished": b["date"], "dateModified": b.get("updated", b["date"]), "author": {"@id": SITE + "/#founder"},
                          "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": {"@id": url + "#webpage"}, "articleSection": b["cat"],
                          "inLanguage": "en", "isPartOf": {"@id": SITE + "/blog#blog"}})
        if rel == "blog.html":
            graph.append({"@type": "Blog", "@id": SITE + "/blog#blog", "url": SITE + "/blog", "name": "Sorvel blog", "publisher": {"@id": SITE + "/#org"},
                          "blogPost": [{"@type": "BlogPosting", "@id": f"{SITE}/blog/{b['slug']}#article", "headline": b["h1"], "url": f"{SITE}/blog/{b['slug']}", "datePublished": b["date"]} for b in BLOG]})
        if is_case:
            graph.append({"@type": "CreativeWork", "@id": url + "#work", "name": h1, "headline": title.split("|")[0].strip(),
                          "description": desc, "image": og, "url": url, "creator": {"@id": SITE + "/#org"},
                          "author": {"@id": SITE + "/#org"}, "inLanguage": "en"})
        qa = re.findall(r'<details class="acc__item"[^>]*><summary>(.*?)</summary><div class="acc__a">(.*?)</div></details>', s, re.S)
        if qa:
            graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
                {"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for q, a in qa]})
    s = re.sub(r'<div class="(svc__stage|sx |hw-plane|pg-hero__vis)(?![^>]*data-nosnippet)', r'<div data-nosnippet class="\1', s)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    tags.append(f'<script type="application/ld+json">{ld}</script>')
    block = START + "\n  " + "\n  ".join(tags) + "\n  " + END + "\n"
    anchor = dm.group(0) if dm else "<title>"
    i = s.index(anchor); j = s.index("\n", i) + 1 if dm else i
    s = s[:j] + "  " + block + s[j:]
    s = re.sub(r'(<!-- /seo -->\n)[ \t]+', r'\1  ', s)

    pre = "../" * rel.count("/")
    # self-hosted fonts instead of Google Fonts (privacy + speed)
    s = re.sub(r'[ \t]*<link[^>]*fonts\.(googleapis|gstatic)\.com[^>]*>\n', '', s)
    if "css/fonts.css" not in s:
        k = s.index('<link rel="stylesheet"')
        s = s[:k] + (f'<link rel="preload" href="{pre}fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin />\n'
                     f'  <link rel="preload" href="{pre}fonts/hanken-grotesk-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin />\n'
                     f'  <link rel="stylesheet" href="{pre}css/fonts.css?v=1" />\n  ') + s[k:]

    # phone menu: new button + full-screen panel on every page (index and case pages have hand-built headers)
    NEW_BURGER = '<button class="nav__burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span class="nav__bl" aria-hidden="true"><b>Menu</b><b>Close</b></span><span class="nav__ic" aria-hidden="true"><i></i><i></i></span></button>'
    s = re.sub(r'<button class="nav__burger"[^>]*><span></span><span></span></button>\s*<a class="btn btn--primary nav__mcta"[^>]*>.*?</a>(?:</span>)*', NEW_BURGER, s, flags=re.S)
    if 'id="mnav"' not in s and 'class="nav__burger"' in s:
        act = "work" if rel.startswith("work/") else ""
        s = s.replace("  </header>\n", "  </header>\n" + _mnav(pre, act), 1)

    # services mega menu + grouped phone menu on every page (hand-built pages included)
    s = re.sub(r'<!--mega-->.*?<!--/mega-->|<div class="nav__menu">.*?</small></a></div>', lambda m: _mega(pre), s, count=1, flags=re.S)
    s = s.replace('<div class="nav__dd"><a href', '<div class="nav__dd nav__dd--mega"><a href', 1)
    s = re.sub(r'<!--mnav-->.*?<!--/mnav-->|<div class="mnav__svc">.*?</small></a></div>', lambda m: _msvc(pre), s, count=1, flags=re.S)

    # blog: link in the footer "Studio" column and in the phone menu on every page
    if f'Reviews</a><a href="{pre}blog.html">Blog</a>' not in s:
        s = s.replace(f'<a href="{pre}reviews.html">Reviews</a></div>', f'<a href="{pre}reviews.html">Reviews</a><a href="{pre}blog.html">Blog</a></div>', 1)
    if 'class="nav__links"' in s and f'>Blog</a>\n      </nav>' not in s and 'nav__blog' not in s:
        cur = ' class="nav__blog is-current"' if rel == "blog.html" or rel.startswith("blog/") else ' class="nav__blog"'
        s = re.sub(r'(<nav class="nav__links".*?>About</a>)', lambda m: m.group(1) + f'\n        <a href="{pre}blog.html"{cur}>Blog</a>', s, count=1, flags=re.S)
    if 'class="nav__links"' in s and 'nav__reviews' not in s:
        cur = ' class="nav__reviews is-current"' if rel == "reviews.html" else ' class="nav__reviews"'
        s = re.sub(r'(<nav class="nav__links".*?>About</a>)', lambda m: m.group(1) + f'\n        <a href="{pre}reviews.html"{cur}>Reviews</a>', s, count=1, flags=re.S)
    if 'mnav__t">Blog<' not in s:
        s = re.sub(r'(<li style="--i:6"><a class="mnav__link" href="[^"]*reviews\.html"[^>]*>.*?</li>)',
                   lambda m: m.group(1) + f'\n        <li style="--i:7"><a class="mnav__link" href="{pre}blog.html"><span class="mnav__n">07</span><span class="mnav__t">Blog</span></a></li>', s, count=1)
    # service pages: "From the blog" cards above the related links
    GUIDES = {"services/migrations.html": [25, 0], "services/wordpress-to-webflow-migration.html": [1, 0], "services/webflow-agency.html": [29, 19],
              "services/saas-website-design.html": [2, 3], "services/websites.html": [30, 8], "pricing.html": [30, 5],
              "services/seo-aeo.html": [26, 9], "services/shopify-design.html": [34, 15], "services/ai-mvp-cleanup.html": [32, 33], "services/mobile-app-development.html": [33, 32], "services/framer-agency.html": [3, 14], "services/wordpress-development.html": [4, 7],
              "services/cro.html": [13, 8], "services/ux-audit.html": [8, 13], "services/nextjs-development.html": [33, 4], "services/web-app-development.html": [33, 32]}
    if rel in GUIDES and 'class="sec blog-rel"' not in s:
        def _img(b):
            n, alt = b["cover"]
            return (f'<span class="bcard__img"><img src="{pre}img/blog/{n}.webp" srcset="{pre}img/blog/{n}-800.webp 800w, {pre}img/blog/{n}.webp 1600w" '
                    f'sizes="(max-width: 860px) 100vw, 50vw" alt="{alt}" width="1600" height="900" loading="lazy" decoding="async"></span>')
        big = " bcard--big" if len(GUIDES[rel]) == 1 else ""
        cards = "".join(f'<a class="bcard{big}" href="{pre}blog/{BLOG[i]["slug"]}.html">{_img(BLOG[i])}<span class="bcard__in"><span class="bcard__meta"><span class="bcard__cat">{BLOG[i]["cat"]}</span><span>Guide</span></span>'
                        f'<h3>{BLOG[i]["h1"]}</h3><p>{BLOG[i]["card"]}</p><span class="bcard__foot"><span>Read the guide</span><span class="bcard__go" aria-hidden="true">→</span></span></span></a>' for i in GUIDES[rel])
        blk = (f'    <section class="sec blog-rel" data-chapter="Guides">\n      <div class="wrap">\n        <header class="sec__head"><p class="eyebrow">From the blog</p>'
               f'<h2 class="h2">Read before <span class="dim">you decide.</span></h2></header>\n        <div class="bgrid bgrid--2">{cards}</div>\n      </div>\n    </section>\n')
        for anchor in ('    <section class="sec faq"', '    <section class="cs-next'):
            if anchor in s:
                s = s.replace(anchor, blk + anchor, 1); break

    # services list on phones: each row carries its own copy of its preview, so opening a row never moves the rows above it
    if 'class="svc__list"' in s and "svc__stage--m" not in s:
        s = _svc_mobile(s)

    # footer "Popular" row: links to the niche service pages on every page (helps them get found and indexed)
    if 'class="foot__pop"' not in s and '<div class="foot__bottom">' in s:
        pop = "".join(f'<a href="{pre}services/{a}.html">{b}</a>' for a, b in POPULAR)
        s = s.replace('<div class="foot__bottom">', f'<nav class="foot__pop" aria-label="Popular"><span>Popular</span>{pop}</nav>\n      <div class="foot__bottom">', 1)

    # liquid-glass layer on every page (css + ambient background + pointer highlight)
    if "css/glass.css" not in s:
        links = list(re.finditer(r'<link rel="stylesheet" href="[^"]+" />\n', s))
        k = links[-1].end()
        s = s[:k] + f'  <link rel="stylesheet" href="{pre}css/glass.css?v={GLASS_V}" />\n' + s[k:]
    s = re.sub(r'css/glass\.css\?v=\d+', f'css/glass.css?v={GLASS_V}', s)
    # phone typography pass, always the last stylesheet
    s = re.sub(r'[ \t]*<link rel="stylesheet" href="[^"]*css/mobile\.css[^"]*" />\n', '', s)
    s = re.sub(r'[ \t]*<link rel="stylesheet" href="[^"]*css/apple\.css[^"]*" />\n', '', s)
    k = s.index("</head>")
    s = s[:k] + f'  <link rel="stylesheet" href="{pre}css/mobile.css?v={MOBILE_V}" />\n' + s[k:]
    if APPLE:   # Apple-style layer on every page; set APPLE = False to roll back
        k = s.index("</head>")
        s = s[:k] + f'  <link rel="stylesheet" href="{pre}css/apple.css?v={APPLE_V}" />\n' + s[k:]
    if 'class="amb"' not in s:
        s = re.sub(r"(<body[^>]*>)", r'\1\n  <div class="amb" aria-hidden="true"><i></i><i></i><i></i></div>', s, count=1)
    # Google Analytics with consent mode, and the cookie banner (old copies removed first: index.html is edited in place)
    s = re.sub(r'[ \t]*<script>window\.dataLayer=window\.dataLayer.*?</script>\n(?:[ \t]*<script async src="https://www\.googletagmanager\.com/gtag/js[^"]*"></script>\n)?', "", s, flags=re.S)
    s = re.sub(r'[ \t]*<div class="ck" id="ck".*?</div></div>\n[ \t]*<style>\.ck\{.*?</style>\n[ \t]*<script>\(function\(\)\{var b=document\.getElementById\("ck"\).*?</script>\n', "", s, flags=re.S)
    s = s.replace("</head>", GA_HEAD + "</head>", 1)  # no banner: GA runs cookieless (consent denied) unless a visitor accepted earlier
    if 'class="wa-fab"' not in s:   # floating WhatsApp button on every page
        s = s.replace("</body>", WA_FAB + "\n</body>", 1)
    if "js/glass.js" not in s:
        s = s.replace("</body>", f'  <script src="{pre}js/glass.js?v={GLASS_V}"></script>\n</body>', 1)
    s = re.sub(r'js/glass\.js\?v=\d+', f'js/glass.js?v={GLASS_V}', s)
    s = re.sub(r'css/case\.css(\?v=\d+)?"', f'css/case.css?v={CASE_V}"', s)
    s = re.sub(r'(img/work/(?:' + IMG_FRESH + r')/[\w-]+\.webp)(\?v=\d+)?', rf'\1?v={IMG_V}', s)
    s = re.sub(r'css/pages\.css(\?v=\d+)?"', f'css/pages.css?v={PAGES_V}"', s)
    s = re.sub(r'img/brand/(logo\.svg|favicon\.svg|favicon-32\.png|apple-touch-icon\.png)(\?v=\d+)?"', lambda m: f'img/brand/{m.group(1)}?v={BRAND_V}"', s)

    for _a, _v in ASSET_V.items():
        s = re.sub(re.escape(_a) + r'(\?v=\d+)?"', f'{_a}?v={_v}"', s)
    # big cover screenshots: lower priority than the headline text
    s = re.sub(r'(<div class="cs-cover[^"]*"[^>]*>.*?</section>)', lambda m: re.sub(r'<img(?![^>]*fetchpriority)', '<img fetchpriority="low"', m.group(1)), s, count=1, flags=re.S)
    # decorative image walls load after the page (keeps first paint fast on phones)
    def _wall(m):
        blk = m.group(0)
        blk = re.sub(r'<img src="([^"]+)"', r'<img data-src="\1" src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="', blk)
        return re.sub(r' loading="(eager|lazy)"', '', blk)
    s = re.sub(r'<div class="sx-wall".*?</div>\n</div>', _wall, s, flags=re.S)
    # defer page scripts: text paints before animations start
    s = re.sub(r'<script src="([^"]+)"(?![^>]*\bdefer)', r'<script defer src="\1"', s)
    # accessibility fixes flagged by Lighthouse
    s = s.replace(' role="tablist"', '')
    s = re.sub(r' role="tab" aria-selected="(true|false)"', r' aria-expanded="\1"', s)
    s = re.sub(r'(class="(?:score__stars|rcard__stars)")(?! role=)', r'\1 role="img"', s)
    s = re.sub(r'(<a class="case__media[^"]*"[^>]*?) aria-label="[^"]*"', r'\1', s)
    # client logos: real width/height so the browser reserves the right space
    def _logo(m):
        tag, src, hpx = m.group(0), m.group(1), int(m.group(2))
        if " width=" in tag: return tag
        try:
            from PIL import Image
            w, h = Image.open(os.path.join(W, src.lstrip("./").replace("../", ""))).size
        except Exception:
            return tag
        return tag.replace("<img ", f'<img width="{round(w * hpx / h)}" height="{hpx}" ', 1)
    s = re.sub(r'<img[^>]*src="((?:\.\./)?img/logos/[^"]+)"[^>]*style="height:(\d+)px"[^>]*>', _logo, s)
    s = re.sub(r'(<img[^>]*img/logos/[^>]*?)style="height:(\d+)px"', r'\1style="--h:\2px"', s)

    # bundle all stylesheets into one file (one render-blocking request instead of ~9)
    links = re.findall(r'[ \t]*<link rel="stylesheet" href="((?:\.\./)*)css/([a-z-]+\.css)(?:\?v=\d+)?" ?/?>\n?', s)
    if len(links) > 1:
        import hashlib
        links = [l for i, l in enumerate(links) if l[1] not in [x[1] for x in links[i + 1:]]]   # drop repeats, keep the later one
        css = "".join(open(f"{W}/css/{n}", encoding="utf-8").read() + "\n" for _, n in links)
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)                     # minify: comments
        css = re.sub(r"\s+", " ", css)                                      # whitespace runs
        css = re.sub(r"\s*([{};,>])\s*", r"\1", css).replace(";}", "}")   # around punctuation (not ':' or '+', they matter in selectors/calc)
        name = "b-" + hashlib.md5(css.encode()).hexdigest()[:10] + ".css"
        if not os.path.exists(f"{W}/css/{name}"): open(f"{W}/css/{name}", "w", encoding="utf-8").write(css)
        first = [True]
        def _bl(m):
            if first[0]:
                first[0] = False
                if rel in INLINE_CSS:   # home page: CSS inline, saves a render-blocking round trip on mobile
                    return f'  <style data-css="{" ".join(n for _, n in links)}">{css}</style>\n'
                return f'  <link rel="stylesheet" href="{m.group(1)}css/{name}" data-css="{" ".join(n for _, n in links)}" />\n'
            return ""
        s = re.sub(r'[ \t]*<link rel="stylesheet" href="((?:\.\./)*)css/[a-z-]+\.css(?:\?v=\d+)?" ?/?>\n?', _bl, s)
    # tables in articles: give each cell its column name, shown as a label when the table turns into cards on phones
    def _tbl(m):
        t = m.group(0)
        hd = re.search(r"<thead>(.*?)</thead>", t, re.S)
        if not hd: return t
        names = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", hd.group(1), re.S)]
        def _row(r):
            n = [0]
            def _td(c):
                i = n[0]; n[0] += 1
                attrs = c.group(1) or ""
                if "data-l=" in attrs or i >= len(names) or not names[i]: return c.group(0)
                return f'<td data-l="{html.escape(names[i])}"{attrs}>'
            return re.sub(r"<td(\s[^>]*)?>", _td, r.group(0))
        return re.sub(r"<tr>.*?</tr>", _row, t, flags=re.S)
    s = re.sub(r'<div class="post-table".*?</table>', _tbl, s, flags=re.S)
    # lazy-load images below the first section
    body_start = s.find("</section>")
    if body_start > 0:
        head, tail = s[:body_start], s[body_start:]
        tail = re.sub(r"<img(?![^>]*\bloading=)", '<img loading="lazy"', tail)
        tail = re.sub(r"<img(?![^>]*\bdecoding=)", '<img decoding="async"', tail)
        s = head + tail
    open(path, "w", encoding="utf-8").write(s)
    return None if closed(rel) else (url, rel)

for _b in glob.glob(W + "/css/b-*.css"): os.remove(_b)
pages = [process(p) for p in sorted(glob.glob(W + "/**/*.html", recursive=True))]
pages = [p for p in pages if p]
def prio(rel):
    if rel == "index.html": return "1.0"
    if rel in ("work.html", "contact.html", "pricing.html") or rel.startswith("services/"): return "0.9"
    if rel.startswith("work/"): return "0.8"
    if rel in ("privacy.html", "terms.html"): return "0.3"
    return "0.7"
urls = "\n".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{prio(r)}</priority></url>"
                 for u, r in sorted(pages, key=lambda x: (-float(prio(x[1])), x[0])))
open(W + "/sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
AI_BOTS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Google-Extended', 'Bingbot', 'Applebot-Extended']
open(W + "/robots.txt", "w").write("".join(f"User-agent: {b}\nAllow: /\n\n" for b in AI_BOTS) + f"User-agent: *\nAllow: /\nDisallow: /404\n\nSitemap: {SITE}/sitemap.xml\n")
def _desc(rel):
    m = re.search(r'<meta name="description" content="([^"]*)"', open(W + "/" + rel).read())
    return html.unescape(m.group(1)) if m else ""
def _ttl(rel): return text(re.search(r"<title>(.*?)</title>", open(W + "/" + rel).read(), re.S).group(1)).split(" | ")[0]
def _list(rels): return "\n".join(f"- [{_ttl(r)}]({clean_url(r)}): {_desc(r)}" for r in rels)
_svc = sorted(f"services/{f}" for f in os.listdir(W + "/services") if f.endswith(".html"))
_blog = sorted(f"blog/{f}" for f in os.listdir(W + "/blog") if f.endswith(".html"))
open(W + "/llms.txt", "w").write(f"""# Sorvel Agency

> Sorvel Agency (sorvel.agency), also called Sorvel, is a website design and development studio led by Mykola Tanasiichuk. It designs in Figma and builds marketing websites in Webflow, Framer and WordPress, online stores in Shopify, custom sites in Next.js and Astro, and web and mobile apps. It also does product UI, brand identity, SEO and AI search optimisation. It works with businesses in every industry: SaaS, fintech, AI, e-commerce, real estate, healthcare, legal, travel, education and local services. Clients are worldwide; work is fully remote.

## Key facts

- Official website: {SITE}. Not affiliated with other companies that use the name Sorvel
- Founder and design lead: Mykola Tanasiichuk, 11+ years in web and product design
- 600+ completed projects and 600+ five-star client reviews on Upwork and Fiverr Pro
- Top Rated on Upwork and a verified Fiverr Pro seller, 100% Job Success
- Platforms: Webflow, Framer, WordPress, Shopify, Next.js and Astro (design and build); Figma for all design work
- Specialities: company websites for any industry, SaaS and fintech websites, e-commerce and Shopify design, real estate, healthcare, legal and travel websites, WordPress to Webflow migrations, landing pages, product UI and design systems, brand identity
- Free mini-audit: send a website address and get the five main problems with screenshots and fixes, by email within 2 working days ({SITE}/#mini-audit)
- Every project gets a written plan with scope, timeline and a fixed price within 24 hours; no call required
- Prices (USD): website design and build from $4,900 (up to 5 pages), $7,900 (5 to 10 pages with CMS), custom from $10,500; landing page from $2,400; product and mobile app design from $4,800; brand identity from $3,900; website migration from $2,900; UX audit $750; SEO and AEO from $1,500/month; conversion optimisation from $1,500/month; web app development from $17,500; mobile app development from $24,500; custom Next.js or Astro from $9,900; AI MVP cleanup from $2,900; pitch decks from $1,900; monthly design or development plan $4,200/month, both $7,000/month; 25-hour pack $2,250
- Contact: {SITE}/contact (brief form), Telegram https://t.me/tanasiychuk8

## Services

{_list(_svc)}

## Case studies

{_list(sorted(OPEN_CASES))}

## Guides

{_list(_blog)}

## Company

- [Pricing]({SITE}/pricing): Fixed project prices, monthly plans and an hourly pack
- [Process]({SITE}/process): How a project runs, from brief to launch
- [Glossary]({SITE}/glossary): Plain definitions of website design, Webflow, SEO, migration and AEO terms
- [Reviews]({SITE}/reviews): Client reviews from Upwork and Fiverr Pro
- [About]({SITE}/about): The studio and its founder
- [Contact]({SITE}/contact): Send a brief and get a fixed quote within 24 hours
""")

open(W + "/_headers", "w").write("""/img/*
  Cache-Control: public, max-age=604800
/css/*
  Cache-Control: public, max-age=31536000, immutable
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/js/*
  Cache-Control: public, max-age=31536000, immutable
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
""")
print(f"SEO: {len(pages)} pages in sitemap, domain {SITE}")
